#!/usr/bin/env Rscript
# Independent partial external validation of institutional/interpersonal trust in ESS11.
suppressPackageStartupMessages({
  library(data.table)
  library(lavaan)
  library(jsonlite)
})
root <- normalizePath(getwd(),winslash="/",mustWork=TRUE)
infile <- file.path(root,"data","external","ESS11e04_2.csv")
outdir <- file.path(root,"outputs");dir.create(outdir,showWarnings=FALSE,recursive=TRUE)
if (!file.exists(infile)) stop("ESS11 data not found: place the authentic edition 4.2 CSV at data/external/ESS11e04_2.csv")
inst <- c("trstep","trstun","trstprl","trstlgl","trstplt","trstprt")
social <- c("ppltrst","pplfair","pplhlp")
items <- c(inst,social)
required <- c("cntry","anweight",items)
header <- names(fread(infile,nrows=0,showProgress=FALSE,check.names=FALSE))
missing_cols <- setdiff(required,header)
if(length(missing_cols)) stop(paste("Missing ESS columns:",paste(missing_cols,collapse=", ")))
dt <- fread(infile,select=required,showProgress=FALSE,check.names=FALSE)
dt[,cntry:=trimws(as.character(cntry))]
dt[,anweight:=suppressWarnings(as.numeric(anweight))]
for(v in items) {
  dt[, (v):=suppressWarnings(as.numeric(get(v)))]
  dt[get(v) %in% c(77,88,99),(v):=NA_real_]
  bad <- setdiff(unique(na.omit(dt[[v]])),0:10)
  if(length(bad)) stop(sprintf("Unexpected codes in %s: %s",v,paste(bad,collapse=", ")))
}
cc <- dt[complete.cases(dt[,..items]) & !is.na(cntry) & is.finite(anweight) & anweight>0]
if(nrow(cc)<1000) stop("Too few complete ESS11 cases for external audit")
model_inst <- paste0("institutional =~ ",paste(inst,collapse=" + "))
model1 <- paste0("general_trust =~ ",paste(items,collapse=" + "))
model2 <- paste0("institutional =~ ",paste(inst,collapse=" + "),
                 "\ninterpersonal =~ ",paste(social,collapse=" + "))
fit_inst <- cfa(model_inst,data=as.data.frame(cc),ordered=inst,estimator="WLSMV",
                parameterization="theta",std.lv=TRUE)
fit1 <- cfa(model1,data=as.data.frame(cc),ordered=items,estimator="WLSMV",
            parameterization="theta",std.lv=TRUE)
fit2 <- cfa(model2,data=as.data.frame(cc),ordered=items,estimator="WLSMV",
            parameterization="theta",std.lv=TRUE)
fit_summary <- function(fit) {
  fm <- fitMeasures(fit,c("chisq.scaled","df.scaled","pvalue.scaled",
    "cfi.scaled","tli.scaled","rmsea.scaled","srmr"))
  ss <- standardizedSolution(fit);ss <- ss[ss$op=="=~",]
  list(converged=isTRUE(lavInspect(fit,"converged")),post_check=lavInspect(fit,"post.check"),
       fit_indices=as.list(round(fm,6)),
       standardized_loadings=ss[,c("lhs","rhs","est.std","se","pvalue")])
}
weighted_cor <- function(x,y,w) {
  ok <- is.finite(x)&is.finite(y)&is.finite(w)&w>0
  x=rank(x[ok],ties.method="average");y=rank(y[ok],ties.method="average");w=w[ok]
  mx=sum(w*x)/sum(w);my=sum(w*y)/sum(w)
  vx=sum(w*(x-mx)^2)/sum(w);vy=sum(w*(y-my)^2)/sum(w)
  if(vx<=0||vy<=0) return(NA_real_)
  sum(w*(x-mx)*(y-my))/sum(w)/sqrt(vx*vy)
}
country_stats <- lapply(sort(unique(cc$cntry)),function(g) {
  d <- cc[cntry==g]
  list(country=g,n=nrow(d),
       weighted_means=setNames(lapply(items,function(v)sum(d$anweight*d[[v]])/sum(d$anweight)),items),
       rho_trstep_ppltrst=weighted_cor(d$trstep,d$ppltrst,d$anweight),
       rho_trstun_ppltrst=weighted_cor(d$trstun,d$ppltrst,d$anweight),
       rho_trstep_trstun=weighted_cor(d$trstep,d$trstun,d$anweight))
})
rr <- tryCatch(lavResiduals(fit2,type="cor.bentler",se=FALSE,zstat=FALSE,
                            summary=FALSE,drop.list.single.group=FALSE),
               error=function(e)list(error=conditionMessage(e)))
residual_mats <- function(x) {
  if(is.matrix(x)) return(list(x))
  if(is.list(x)&&is.matrix(x$cov)) return(list(x$cov))
  if(is.list(x)) return(unlist(lapply(x,residual_mats),recursive=FALSE))
  list()
}
mats <- residual_mats(rr)
residuals <- lapply(seq_along(mats),function(i) {
  m=mats[[i]];v=m[upper.tri(m,diag=FALSE)]
  list(block=i,max_abs_residual_correlation=max(abs(v),na.rm=TRUE),
       count_abs_residual_gt_0_05=sum(abs(v)>0.05,na.rm=TRUE),
       count_abs_residual_gt_0_10=sum(abs(v)>0.10,na.rm=TRUE))
})
report <- list(
 status="ESS11_independent_partial_external_trust_validation",
 source="ESS11 integrated file edition 4.2 (2023)",
 doi="10.21338/ess11e04_2",
 complete_n=nrow(cc),countries=sort(unique(cc$cntry)),
 variables=list(institutional=inst,interpersonal=social),
 missing_codes=list("77"="refusal","88"="dont_know","99"="no_answer"),
 weight="anweight; primary pooled cross-country analysis weight recommended by ESS",
 cfa_weighting="Unweighted WLSMV ordinal CFA; design-based uncertainty is not claimed for the CFA. Weighted within-country rank associations use anweight.",
 institutional_only_six_item_model=fit_summary(fit_inst),
 general_trust_one_factor=fit_summary(fit1),two_correlated_factors=fit_summary(fit2),
 two_factor_correlation=parameterEstimates(fit2,standardized=TRUE)[
   parameterEstimates(fit2)$op=="~~" &
   parameterEstimates(fit2)$lhs=="institutional" &
   parameterEstimates(fit2)$rhs=="interpersonal",
   c("lhs","op","rhs","est","se","z","pvalue","std.all")],
 residual_correlation_diagnostics=residuals,
 weighted_country_statistics=country_stats,
 limits=c(
  "ESS11 is independent of CES but shares only two exact CES institutional items: European Parliament and United Nations.",
  "The ESS institutional block is broader (national parliament, legal system, politicians, political parties); it is not a direct five-item CES replication.",
  "The ESS file has no directly equivalent probabilistic expectation distributions for CES MAM/ERPS; CCA bridge replication is not possible from these variables.",
  "CFA is unweighted WLSMV and is a measurement diagnostic, not design-based population inference.",
  "Country statistics are aggregate-only; no respondent identifiers or scores are exported.",
  "No respondent-level linkage between ESS and CES is performed."
 ))
manifest_path <- file.path(root,"outputs","ess11_download_manifest.json")
manifest <- if(file.exists(manifest_path)) fromJSON(manifest_path,simplifyVector=FALSE) else list(source_file="user-provided authentic ESS11 edition 4.2 CSV")
hash_line <- tryCatch(system2("sha256sum",shQuote(infile),stdout=TRUE),error=function(e)character())
if(length(hash_line)) manifest$sha256 <- sub(" .*","",hash_line[1])
manifest$complete_case_n <- nrow(cc)
manifest$countries <- sort(unique(cc$cntry))
writeLines(toJSON(manifest,auto_unbox=TRUE,pretty=TRUE),manifest_path)
report$source_metadata <- manifest
out <- file.path(outdir,"psychobusiness_ess11_external_trust_validation.json")
writeLines(toJSON(report,auto_unbox=TRUE,pretty=TRUE,null="null",na="null",digits=8),out)
cat(toJSON(list(status=report$status,n=nrow(cc),countries=length(unique(cc$cntry)),output=out),auto_unbox=TRUE))
