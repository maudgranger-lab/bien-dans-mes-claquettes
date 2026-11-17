# Graphiques du carrousel de 4 images carrées (réseaux sociaux, équipe pédagogique).
# Usage (depuis rapport/) : pixi run Rscript carrousel.R
# Écrit carrousel/cercles.png et carrousel/metropole.png, puis carrousel.typ compose les 4 images :
#   pixi run quarto typst compile carrousel.typ "carrousel/carrousel-{p}.png" --ppi 144
# Chiffres repris du rapport d'exercice (bdmc_exercice.qmd), eux-mêmes vérifiés dans l'article d'analyse.
library(ggplot2)
library(dplyr)
library(tibble)
source("R/charte.R")
dir.create("carrousel", showWarnings = FALSE)

# Image 2 : six cercles de comparaison, en demi-disque.
cercle <- function(r, id, n = 240) {
  t <- seq(0, pi, length.out = n)
  tibble(id = id, x = c(r * cos(t), -r, r), y = c(r * sin(t), 0, 0))
}
rings <- tibble(r = 1:6,
                nom = c("Province\nSud", "Nouvelle-Calédonie", "Pacifique français", "Outre-mer", "France",
                        "Monde et ONU"),
                fond = c("#eb6834", "#f2a07a", "#f7c9b0", "#dfe8f4", "#c9d9ee", "#b3c9e6"))
poly <- bind_rows(lapply(6:1, \(r) cercle(r, r))) |> mutate(id = factor(id, 6:1))
p <- ggplot() +
  geom_polygon(data = poly, aes(x, y, group = id, fill = id), colour = "white", linewidth = 1.6) +
  geom_text(data = rings, aes(0, r - c(0.58, rep(0.5, 5)), label = nom), size = c(4.3, 5.4, 5.4, 5.4, 5.4, 5.4),
            family = POLICE, lineheight = 0.85,
            colour = c("white", INK, INK, INK, INK, INK), fontface = c("bold", rep("plain", 5))) +
  scale_fill_manual(values = setNames(rings$fond, rings$r), guide = "none") +
  coord_fixed(xlim = c(-6.05, 6.05), ylim = c(-0.05, 6.05), expand = FALSE) +
  theme_void(base_family = POLICE)
ggsave("carrousel/cercles.png", p, width = 8, height = 4, dpi = 200, bg = "transparent", device = ragg::agg_png)

# Image 3 : élèves de 3e, province Sud 2022 et métropole 2021 (EnCLASS 2021, tableau 3).
mt <- tribble(~produit, ~ps, ~met,
              "Cigarette électronique\n(déjà essayée)", 60.3, 34.2, "Alcool (30 jours)", 32.0, 31.8,
              "Tabac (30 jours)", 26.2, 10.2, "Cannabis (30 jours)", 14.4, 3.9) |>
  mutate(produit = factor(produit, rev(produit)))
v <- \(x) sub(".", ",", format(x, nsmall = 1), fixed = TRUE)
p <- ggplot(mt, aes(y = produit)) +
  geom_segment(aes(x = met, xend = ps, yend = produit), colour = AXIS, linewidth = 3) +
  geom_point(aes(x = met), colour = INK2, size = 7) +
  geom_point(aes(x = ps), colour = "#eb6834", size = 7) +
  geom_text(aes(x = pmin(ps, met), label = paste(v(pmin(ps, met)), "%")), hjust = 1.35, size = 5.6,
            family = POLICE, colour = ifelse(mt$ps < mt$met, "#c4501f", INK2)) +
  geom_text(aes(x = pmax(ps, met), label = paste(v(pmax(ps, met)), "%")), hjust = -0.3, size = 5.6,
            family = POLICE, fontface = "bold", colour = ifelse(mt$ps >= mt$met, "#c4501f", INK2)) +
  scale_x_continuous(limits = c(-4, 72), breaks = NULL) +
  labs(x = NULL, y = NULL) +
  theme_void(base_family = POLICE) +
  theme(axis.text.y = element_text(colour = INK, size = 17, hjust = 1, lineheight = 0.9,
                                   margin = margin(r = 6)))
ggsave("carrousel/metropole.png", p, width = 8, height = 4.2, dpi = 200, bg = "transparent",
       device = ragg::agg_png)
