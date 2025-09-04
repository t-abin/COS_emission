library(openair)
library(tidyverse)
library(conflicted)
library(RColorBrewer)  # For custom color palettes
library(grid)

conflicts_prefer(dplyr::filter)

# getwd()
output_folder <- "reports/figures/Revision_1/SI"


# Load data efficiently
datafolder <- "npj_COS_git/data"
datapath <- file.path(datafolder, "hyy_COS_30min_2013_2022_merged.csv")
data_COS <- read.csv(datapath)
data_COS$date <- as.Date(data_COS$Datetime)


# Subset data for June and July
data_subset_summer <- data_COS %>% 
  filter(format(date, "%m") %in% c("06", "07"))


# Daytime and Nighttime data positive flux subsets

pos_day_data_subset <- data_subset_summer %>% filter(sol_angle > 0, COS_flux > 1)




# Color palette
my_colors <- brewer.pal(8, "Blues")
col_lbl <- expression(F["COS"] * " " * " (pmol m"^2 * " s"^-1 * ")")


### subset plots for 2020-22
pos_day_data_2020_22 <- pos_day_data_subset %>% filter(format(date, "%Y")
                                                 %in% c("2020", "2021","2022"))


polar_plot_day_wmean <- polarPlot(
  pos_day_data_2020_22,
  pollutant = "COS_flux",
  x = "U",
  wd = "WD",
  type = "year",
  layout = c(3, 1),
  upper = 9,
  cols = my_colors,
  # statistic = "nwr",
  statistic = "mean",

  limits = c(0.00, 14.0),
  exclude.missing = TRUE,
  force.positive = FALSE,
  key.header = "Mean",  # <-- fixes legend title
  key.footer = col_lbl           # units below the colorbar
)

output_file <- file.path(output_folder, "Fig_s12_polar_plot_COS_day_pos_2020_22.png")
png(output_file, units = "in", width = 6.8, height = 2.6, res = 600)
print(polar_plot_day_wmean)
dev.off()
