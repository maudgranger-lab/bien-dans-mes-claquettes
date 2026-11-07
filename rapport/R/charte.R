# Charte graphique du rapport PDF : mêmes couleurs que le notebook Kaggle (.claude/rules/code-style.md).
library(ggplot2)

INK <- "#0b0b0b"; INK2 <- "#52514e"; MUTED <- "#898781"; GRID <- "#e1e0d9"; AXIS <- "#c3c2b7"; SURFACE <- "#ffffff"
EDITION <- c("2022" = "#eb6834", "2025" = "#2a78d6")
GENRE <- c("Fille" = "#6250d6", "Garçon" = "#1baf7a")
# Rampe ordinale : les trois teintes de code-style.md, précédées d'un bleu très clair pour une 4e classe.
SEQ4 <- c("#cfe0f8", "#86b6ef", "#2a78d6", "#104281")
POLICE <- "Segoe UI"

theme_bdmc <- function(base = 9.5) {
  theme_minimal(base_size = base, base_family = POLICE) +
    theme(
      text = element_text(colour = INK2),
      plot.title = element_text(colour = INK, face = "bold", size = rel(1.25), margin = margin(b = 4)),
      plot.title.position = "plot",
      plot.subtitle = element_text(colour = INK2, size = rel(1), margin = margin(b = 10)),
      plot.caption = element_text(colour = MUTED, size = rel(0.8), hjust = 0, margin = margin(t = 10)),
      plot.caption.position = "plot",
      axis.text = element_text(colour = INK2),
      axis.title = element_text(colour = MUTED, size = rel(0.9)),
      panel.grid.major = element_line(colour = GRID, linewidth = 0.3),
      panel.grid.minor = element_blank(),
      strip.text = element_text(colour = INK, face = "bold", hjust = 0, size = rel(1)),
      legend.position = "top", legend.justification = "right", legend.title = element_blank(),
      legend.text = element_text(colour = INK2),
      plot.background = element_rect(fill = SURFACE, colour = NA),
      plot.margin = margin(6, 10, 6, 6)
    )
}

# Pourcentage à la française : 26,2 %
pct_fr <- function(x, acc = 0.1) scales::label_percent(accuracy = acc, decimal.mark = ",", suffix = " %")(x)
nb_fr <- function(x) format(x, big.mark = " ", scientific = FALSE, trim = TRUE)

# Intervalle de confiance à 95 % d'une proportion (Wilson), comme dans le notebook.
wilson <- function(k, n, z = 1.96) {
  p <- k / n; d <- 1 + z^2 / n
  c <- (p + z^2 / (2 * n)) / d
  m <- z * sqrt(p * (1 - p) / n + z^2 / (4 * n^2)) / d
  data.frame(bas = c - m, haut = c + m)
}

# Légende de source repliée pour tenir dans la largeur de la page.
src <- function(..., largeur = 128) paste(strwrap(paste0(...), largeur), collapse = "\n")

# Écarte des étiquettes verticalement (fin de courbes) pour qu'elles ne se chevauchent pas.
etaler <- function(y, ecart) {
  o <- order(y); v <- y[o]
  for (i in seq_along(v)[-1]) v[i] <- max(v[i], v[i - 1] + ecart)
  y[o] <- v; y
}
