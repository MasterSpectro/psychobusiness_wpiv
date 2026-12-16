#!/usr/bin/env Rscript
# Ordinal CFA and measurement-invariance gate for the five-item CES institutional-trust block.
# Aggregate outputs only; no respondent-level coordinates or scores are exported.
suppressPackageStartupMessages({
  library(data.table)
  library(lavaan)
  library(semTools)
})
root <- normalizePath(file.path(getwd()), winslash="/", mustWork=TRUE)
raw_path <- file.path(root,"data","raw","ecb.CES_data_2026_monthly.en.csv")
out_dir <- file.path(root,"outputs")
dir.create(out_dir,showWarnings=FALSE,recursive=TRUE)
items <- paste0("c8011_",1:5)
id <- "a0010"; country <- "a0020"; wave <- "a0030"; weight <- "wgt"
waves <- c("74","77","80")
model <- paste0("trust =~ ",paste(items,collapse=" + "))
special <- c("-888","-666","-777","-555","-999")
clean_code <- function(x) {
  x <- trimws(as.character(x))
  x[x %in% c("", "NA")] <- NA_character_
  # CES CSV exports may serialize integer response codes as e.g. "1.0".
  # Canonicalize only integer-valued numeric strings; preserve all other tokens.
  x <- sub("^(-?[0-9]+)\\.0+$", "\\1", x)
  x
}
fit_group_models <- function(dat, group_var, label) {
  dat[[group_var]] <- droplevels(factor(dat[[group_var]]))
  groups <- levels(dat[[group_var]])
  counts <- as.data.frame(table(dat[[group_var]]),stringsAsFactors=FALSE)
  names(counts) <- c("group","n")
  if (length(groups)<2) return(list(status="not_estimable",reason="Fewer than two groups",group_counts=counts))
  if (any(counts$n < 500)) return(list(status="not_estimable",reason="At least one group has fewer than 500 complete cases",group_counts=counts))
  # Keep the original 0-10 response scale. Do not merge categories post hoc.
  category_audit <- list()
  for (g in groups) {
    dg <- dat[dat[[group_var]]==g,,drop=FALSE]
    for (v in items) {
      observed <- sort(unique(as.character(dg[[v]])))
      absent <- setdiff(as.character(0:10),observed)
      category_audit[[paste(g,v,sep=":")]] <- list(observed=observed,absent=absent)
    }
  }
  absent_any <- any(vapply(category_audit,function(z)length(z$absent)>0,logical(1)))
  if (absent_any) return(list(status="category_support_failure",reason="At least one group-item cell lacks one or more 0-10 response categories; no post-hoc collapsing was performed.",group_counts=counts,category_audit=category_audit))
  fit_one <- function(equal="") {
    # Explicit Wu-Estabrook categorical identification. Do not rely on lavaan's
    # implicit defaults for the configural model or on a continuous-item template.
    syntax <- semTools::measEq.syntax(
      configural.model=model, data=dat, ordered=items,
      parameterization="theta", ID.fac="std.lv",
      ID.cat="Wu.Estabrook.2016", group=group_var,
      group.equal=equal
    )
    cfa(as.character(syntax), data=dat, group=group_var, ordered=items,
        estimator="WLSMV", parameterization="theta", missing="listwise")
  }
  # Wu-Estabrook sequence: configural -> thresholds -> thresholds + loadings.
  fits <- list(configural=fit_one(""),
               thresholds=fit_one("thresholds"),
               thresholds_loadings=fit_one(c("thresholds","loadings")))
  summarize <- function(fit) {
    fm <- fitMeasures(fit,c("chisq.scaled","df.scaled","pvalue.scaled",
      "cfi","tli","rmsea","cfi.scaled","tli.scaled","rmsea.scaled","srmr"))
    ss <- as.data.frame(standardizedSolution(fit))
    ss <- ss[ss$op=="=~",]
    ss$group_label <- groups[ss$group]
    list(converged=isTRUE(lavInspect(fit,"converged")),
         post_check=lavInspect(fit,"post.check"),
         fit_indices=as.list(round(fm,5)),
         standardized_loadings=ss[,c("group","group_label","lhs","rhs","est.std","se","pvalue")],
         nobs=lavInspect(fit,"nobs"))
  }
  comparison <- tryCatch({
    x <- anova(fits$configural,fits$thresholds,fits$thresholds_loadings)
    as.data.frame(x)
  },error=function(e)list(error=conditionMessage(e)))
  fit_table <- lapply(fits,function(fit) fitMeasures(fit,c("cfi.scaled","tli.scaled","rmsea.scaled","srmr")))
  fit_delta <- list(
    thresholds_minus_configural=list(delta_cfi=unname(fit_table$thresholds["cfi.scaled"]-fit_table$configural["cfi.scaled"]),
      delta_rmsea=unname(fit_table$thresholds["rmsea.scaled"]-fit_table$configural["rmsea.scaled"])),
    thresholds_loadings_minus_thresholds=list(delta_cfi=unname(fit_table$thresholds_loadings["cfi.scaled"]-fit_table$thresholds["cfi.scaled"]),
      delta_rmsea=unname(fit_table$thresholds_loadings["rmsea.scaled"]-fit_table$thresholds["rmsea.scaled"]))
  )
  configural_solution <- as.data.frame(standardizedSolution(fits$configural))
  configural_solution <- configural_solution[configural_solution$op=="=~",]
  loading_ranges <- lapply(split(configural_solution,configural_solution$rhs),
    function(z)list(min=min(z$est.std),max=max(z$est.std),mean=mean(z$est.std)))
  residual_diagnostics <- tryCatch({
    rr <- lavResiduals(fits$configural,type="cor.bentler",se=FALSE,zstat=FALSE,
                      summary=FALSE,drop.list.single.group=FALSE)
    collect_mats <- function(x) {
      if (is.matrix(x)) return(list(x))
      if (is.list(x) && is.matrix(x$cov)) return(list(x$cov))
      if (is.list(x)) return(unlist(lapply(x,collect_mats),recursive=FALSE))
      list()
    }
    mats <- collect_mats(rr)
    lapply(seq_along(mats),function(i) {
      m <- mats[[i]]
      vals <- m[upper.tri(m,diag=FALSE)]
      pairs <- which(upper.tri(m,diag=FALSE),arr.ind=TRUE)
      ord <- order(abs(vals),decreasing=TRUE)
      top <- head(ord,10)
      list(group_index=i,max_abs_residual_correlation=max(abs(vals),na.rm=TRUE),
           count_abs_residual_gt_0_05=sum(abs(vals)>0.05,na.rm=TRUE),
           count_abs_residual_gt_0_10=sum(abs(vals)>0.10,na.rm=TRUE),
           largest_pairs=lapply(top,function(j)list(item_1=rownames(m)[pairs[j,1]],
             item_2=colnames(m)[pairs[j,2]],residual=unname(vals[j]))))
    })
  },error=function(e)list(error=conditionMessage(e)))
  list(status="estimated",method="ordinal CFA, WLSMV, theta parameterization; semTools Wu-Estabrook categorical identification; thresholds constrained before loadings",
       group_variable=group_var,group_counts=counts,category_audit=category_audit,
       models=lapply(fits,summarize),configural_loading_ranges_by_item=loading_ranges,
       residual_correlation_diagnostics=residual_diagnostics,
       fit_index_changes=fit_delta,scaled_difference_tests=comparison,
       decision_rules=list(
         configural="Acceptable approximate fit is a prerequisite; inspect CFI/TLI, RMSEA and SRMR jointly.",
         thresholds="For ordinal indicators, constrain thresholds before constraining loadings; assess absolute fit and nested WLSMV differences.",
         thresholds_loadings="Compare equality of thresholds plus loadings with the threshold-only model; use fit-index changes as descriptive heuristics, not automatic proof.",
         caveat="Country groups are independent respondents within wave 80. Temporal groups are formed by assigning each respondent to at most one of waves 74/77/80 using a fixed random seed; this avoids counting the same panel respondent in multiple groups."
       ))
}
summarize_single_group <- function(dat, label) {
  fit <- cfa(model,data=dat,ordered=items,estimator="WLSMV",
             parameterization="theta",std.lv=TRUE,missing="listwise")
  fm <- fitMeasures(fit,c("chisq.scaled","df.scaled","pvalue.scaled",
    "cfi.scaled","tli.scaled","rmsea.scaled","srmr"))
  rr <- tryCatch(lavResiduals(fit,type="cor.bentler",se=FALSE,zstat=FALSE,
                              summary=FALSE,drop.list.single.group=FALSE),
                 error=function(e)list(error=conditionMessage(e)))
  mats <- if(is.list(rr)&&is.matrix(rr$cov)) list(rr$cov) else if(is.matrix(rr)) list(rr) else list()
  residual_summary <- if(length(mats)) {
    m <- mats[[1]];v <- m[upper.tri(m,diag=FALSE)]
    pairs <- which(upper.tri(m,diag=FALSE),arr.ind=TRUE);ord <- order(abs(v),decreasing=TRUE)
    list(max_abs_residual_correlation=max(abs(v),na.rm=TRUE),
         count_abs_residual_gt_0_05=sum(abs(v)>0.05,na.rm=TRUE),
         count_abs_residual_gt_0_10=sum(abs(v)>0.10,na.rm=TRUE),
         largest_pairs=lapply(head(ord,5),function(j)list(item_1=rownames(m)[pairs[j,1]],
           item_2=colnames(m)[pairs[j,2]],residual=unname(v[j]))))
  } else rr
  list(group=label,n=nrow(dat),converged=isTRUE(lavInspect(fit,"converged")),
       post_check=lavInspect(fit,"post.check"),fit_indices=as.list(round(fm,6)),
       residual_correlation_diagnostics=residual_summary)
}
# Read only needed fields to minimize memory use.
dt <- fread(raw_path,select=c(id,country,wave,weight,items),colClasses="character",showProgress=FALSE)
dt[, (wave):=clean_code(get(wave))]
dt[, (country):=clean_code(get(country))]
dt[, (id):=clean_code(get(id))]
for (v in items) {
  dt[, (v):=clean_code(get(v))]
  dt[get(v) %in% special,(v):=NA_character_]
  bad <- setdiff(unique(na.omit(dt[[v]])),as.character(0:10))
  if (length(bad)) stop(sprintf("%s has unexpected substantive codes: %s",v,paste(bad,collapse=",")))
  dt[, (v):=factor(get(v),levels=as.character(0:10),ordered=TRUE)]
}
dt <- dt[get(wave) %in% waves & !is.na(get(country)) & !is.na(get(id))]
dt[, wgt_num:=suppressWarnings(as.numeric(get(weight)))]
complete <- complete.cases(dt[,..items]) & !is.na(dt$wgt_num) & dt$wgt_num>0
cc <- as.data.frame(dt[complete])
cc$country <- factor(cc[[country]])
cc$wave <- factor(cc[[wave]],levels=waves)
# Wave 80 cross-country test: one row per respondent in the selected wave.
w80 <- cc[cc$wave=="80",]
if (anyDuplicated(w80[[id]])>0) stop("Duplicate respondent records within wave 80.")
country_result <- fit_group_models(w80,"country","country_wave80")
# Temporal comparison: randomly select exactly one observed respondent-wave record.
# Crucially, retain the record from the selected wave; assigning a wave label alone
# would misclassify records from other waves and invalidate the independent-group CFA.
set.seed(20261210)
ids <- unique(cc[[id]])
assignment <- data.frame(id=ids,assigned_wave=NA_character_)
for (i in seq_along(ids)) {
  available <- sort(unique(as.character(cc$wave[cc[[id]]==ids[i]])))
  assignment$assigned_wave[i] <- sample(available,1)
}
temporal <- merge(cc,assignment,by.x=id,by.y="id",all=FALSE,sort=FALSE)
temporal <- temporal[as.character(temporal$wave)==temporal$assigned_wave,]
if (anyDuplicated(temporal[[id]])>0) stop("Temporal assignment did not produce one record per respondent.")
temporal$assigned_wave <- factor(temporal$assigned_wave,levels=waves)
temporal_result <- fit_group_models(temporal,"assigned_wave","temporal_independent_assignment")
single_overall_wave80 <- summarize_single_group(w80,"all_wave80")
single_country_wave80 <- lapply(levels(w80$country),function(g)
  summarize_single_group(w80[w80$country==g,,drop=FALSE],g))
single_temporal <- lapply(levels(temporal$assigned_wave),function(g)
  summarize_single_group(temporal[temporal$assigned_wave==g,,drop=FALSE],g))
# Independent respondent split-half within each country, preserving country composition.
set.seed(20261210)
w80$split_half <- NA_character_
for (g in levels(w80$country)) {
  ids_g <- unique(as.character(w80[[id]][w80$country==g]))
  ids_g <- sample(ids_g,length(ids_g))
  n_a <- floor(length(ids_g)/2)
  ids_a <- ids_g[seq_len(n_a)]
  w80$split_half[w80$country==g & as.character(w80[[id]]) %in% ids_a] <- "A"
  w80$split_half[w80$country==g & !(as.character(w80[[id]]) %in% ids_a)] <- "B"
}
w80$split_half <- factor(w80$split_half,levels=c("A","B"))
split_half_result <- fit_group_models(w80,"split_half","split_half_wave80")
single_split_half <- lapply(levels(w80$split_half),function(g)
  summarize_single_group(w80[w80$split_half==g,,drop=FALSE],g))
# Aggregate response and missingness diagnostics by wave/country.
response_counts <- lapply(waves,function(ww) {
  d <- dt[get(wave)==ww]
  list(wave=ww,raw_n=nrow(d),complete_n=sum(complete & dt[[wave]]==ww),
       country_n=length(unique(na.omit(d[[country]]))),
       item_missing=lapply(items,function(v)sum(is.na(d[[v]]))))
})
names(response_counts) <- waves
report <- list(
 status="psychobusiness_ordinal_cfa_measurement_invariance",
 dataset="ECB CES 2026 Monthly",
 items=items,construct_candidate="Institutional trust in ECB, European Commission, European Parliament, United Nations and national central bank",
 response_scale="0-10 ordered response; explicit unknown/refusal/skip codes treated as missing, not as scale points",
 waves=waves,seed=20261210,
 response_diagnostics=response_counts,
 country_wave80=country_result,
 temporal_wave_groups=temporal_result,
 split_half_wave80=split_half_result,
 single_group_diagnostics=list(overall_wave80=single_overall_wave80,
   country_wave80=single_country_wave80,temporal_groups=single_temporal,
   split_half=single_split_half),
 guardrails=c(
  "This is a one-factor candidate model for a narrow institutional-trust block, not a global Psychobusiness factor.",
  "No item parcels, post-hoc category collapsing, or data-driven modifications are used.",
  "Country invariance is tested in wave 80 only; temporal groups use one randomly assigned observation per respondent to avoid repeated-person duplication.",
  "No survey weights are applied to WLSMV CFA; results are unweighted measurement diagnostics and not design-based population estimates.",
  "Split-half groups are independently sampled within each country; this assesses internal stability, not external replication.",
  "If category support fails, the model is reported as not estimable rather than silently merging response categories.",
  "Measurement invariance is not established merely by model convergence; fit, nested comparisons, parameter stability and sensitivity must all be reviewed.",
  "The high prior alpha may reflect item redundancy; inspect residual dependence and discriminant validity before naming a latent construct.",
  "No respondent-level factor scores are exported; all outputs are aggregate diagnostics."
 ))
out <- file.path(out_dir,"psychobusiness_ordinal_cfa_invariance_trust.json")
writeLines(jsonlite::toJSON(report,auto_unbox=TRUE,pretty=TRUE,null="null",na="null",digits=8),out)
cat(jsonlite::toJSON(list(status=report$status,output=out,
 country_status=country_result$status,temporal_status=temporal_result$status,
 country_groups=length(unique(w80$country)),temporal_groups=length(unique(temporal$assigned_wave))),
 auto_unbox=TRUE))


# Reproducibility note: keep the five institutional trust items separate unless the ordinal measurement gate passes.
