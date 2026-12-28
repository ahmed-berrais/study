# Does your lifestyle change your heartbeat?
# Ahmed Berrais & Mohamed Ali Baya
# Data: real questionnaire, 237 statistics students (package MASS)
library(MASS)
d <- survey
sink_line <- function(t) cat("\n==", t, "==\n")

sink_line("1. Nominal: clapping hand")
T <- table(d$Clap); print(data.frame(ni = c(T), fi = round(c(T)/sum(T), 3), angle = round(360*c(T)/sum(T), 1)))
pie(T)

sink_line("2. Ordinal: sport and smoking")
Exer  <- factor(d$Exer,  levels = c("None", "Some", "Freq"))
Smoke <- factor(d$Smoke, levels = c("Never", "Occas", "Regul", "Heavy"))
print(table(Exer)); print(table(Smoke))
barplot(table(Exer)); barplot(table(Smoke))

sink_line("3. Discrete: age in completed years")
A <- floor(d$Age); T <- table(A); N <- sum(T)
print(data.frame(ni = c(T), fi = round(c(T)/N, 3), Fc = round(cumsum(c(T))/N, 3), FD = round(1 - cumsum(c(T))/N, 3)))
plot(T, type = "h", lwd = 3); plot(ecdf(A))

sink_line("4. Continuous: pulse, classes of width 10")
X <- na.omit(d$Pulse); br <- seq(30, 110, 10)
n <- c(table(cut(X, br, right = FALSE))); N <- sum(n); f <- n/N; Fc <- cumsum(f); ci <- br[-9] + 5
print(data.frame(ci, ni = n, fi = round(f, 3), nc = cumsum(n), Fc = round(Fc, 3), FD = round(1 - Fc, 3)))
hist(X, breaks = br, right = FALSE); lines(ci, n, type = "b")
plot(br, c(0, Fc), type = "b")

sink_line("5. Unequal classes: age")
ab <- c(16, 18, 20, 25, 35, 75); an <- c(table(cut(d$Age, ab, right = FALSE)))
print(data.frame(width = diff(ab), ni = an, corrected = round(an * 2 / diff(ab), 2)))

sink_line("6. Central tendency (class table)")
m <- which.max(n); d1 <- f[m] - f[m-1]; d2 <- f[m] - f[m+1]
Mo <- unname(br[m] + 10 * d1/(d1 + d2))
q <- function(p) { k <- which(Fc >= p)[1]; unname(br[k] + 10 * (p - c(0, Fc)[k]) / f[k]) }
M <- sum(f * ci)
print(round(c(Mode = Mo, Median = q(.5), Mean = M, Geometric = exp(sum(f*log(ci))), Harmonic = 1/sum(f/ci), RawMean = mean(X), RawMedian = median(X)), 2))
print(round(c(Q1 = q(.25), Q3 = q(.75), IQR = q(.75) - q(.25), D9 = q(.9)), 2))

sink_line("7. Dispersion (class table)")
V <- sum(f * (ci - M)^2); s <- sqrt(V)
print(round(c(Range = diff(range(X)), MAD = sum(f*abs(ci - M)), V = V, sigma = s, CV = 100*s/M), 2))
cv <- function(x) { x <- na.omit(x); 100*sqrt(mean((x - mean(x))^2))/mean(x) }
print(round(c(CV_pulse_raw = cv(d$Pulse), CV_height = cv(d$Height), CV_age = cv(d$Age), CV_hand = cv(d$Wr.Hnd)), 1))

sink_line("8. Shape (class table)")
print(round(c(Yule = (q(.75) + q(.25) - 2*q(.5))/(q(.75) - q(.25)), Fisher = sum(f*(ci - M)^3)/s^3, Kurtosis_Ap = sum(f*(ci - M)^4)/s^4), 3))

sink_line("9. Concentration: age")
a <- sort(d$Age); L <- cumsum(a)/sum(a); k <- length(a)
gini <- 1 - sum((c(0, L[-k]) + L)/k); cat("Gini =", round(gini, 3), "\n")
plot(c(0, (1:k)/k), c(0, L), type = "l"); abline(0, 1)

sink_line("10. Sport and pulse: ANOVA")
print(aggregate(Pulse ~ Exer, d, function(x) c(n = length(x), mean = mean(x), sd = sd(x))))
print(summary(aov(Pulse ~ Exer, d)))
boxplot(d$Pulse ~ Exer)
sink_line("    Smoking and pulse: ANOVA")
print(aggregate(Pulse ~ Smoke, d, mean)); print(summary(aov(Pulse ~ Smoke, d)))

sink_line("11. Hand span and height")
o <- na.omit(d[, c("Wr.Hnd", "Height")])
cat("n =", nrow(o), " cov =", cov(o$Wr.Hnd, o$Height), " r =", cor(o$Wr.Hnd, o$Height), "\n")
print(coef(lm(Height ~ Wr.Hnd, o))); plot(o); abline(lm(Height ~ Wr.Hnd, o))
print(round(cor(d[, c("Pulse", "Age", "Height", "Wr.Hnd")], use = "pairwise"), 2))

sink_line("12. Sport x smoking (row %)")
print(round(100*prop.table(table(Exer, Smoke), 1), 1))

sink_line("13. Binomial B(10, 0.2) and Poisson")
print(round(dbinom(0:10, 10, .2), 3))
p <- 11/236; print(round(rbind(binom = dbinom(0:7, 50, p), pois = dpois(0:7, 50*p)), 3)); cat("lambda =", 50*p, "\n")

sink_line("14. Normal model for pulse")
mu <- mean(X); sg <- sd(X); cat("mu =", mu, " sigma =", sg, "\n")
for (j in 1:3) cat(j, "sigma: ", round(100*mean(abs(X - mu) <= j*sg), 1), "%\n")
cat("P(X >= 90) model =", round(1 - pnorm(90, mu, sg), 3), " real =", round(mean(X >= 90), 3), "\n")

sink_line("15. Confidence intervals 95%")
print(t.test(X)$conf.int)
N <- length(X); print((N - 1)*var(X)/qchisq(c(.975, .025), N - 1))
ps <- 47/236; print(ps + c(-1, 1)*qnorm(.975)*sqrt(ps*(1 - ps)/236))
