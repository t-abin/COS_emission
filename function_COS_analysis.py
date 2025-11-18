import pathlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import calendar
from matplotlib.ticker import FixedLocator, FormatStrFormatter
# import matplotlib as mpl
import matplotlib.colors as mc
from matplotlib.cm import ScalarMappable
from matplotlib.markers import MarkerStyle
import pickle
import matplotlib.dates as mdates


def est_clim_month_diel_mean_25_75th(var_ser,n_mn,year_clim):
      # Filter data for years before 2020 and the specified month (n_mn)
    filtered_var_ser = var_ser[(var_ser.index.year < year_clim) & (var_ser.index.month == n_mn)]

    # Group by the hour of the day
    grouped_by_hour = filtered_var_ser.groupby(filtered_var_ser.index.hour)

    # Calculate mean, 25th percentile, and 75th percentile for each hour
    month_diel_clim_mean = grouped_by_hour.apply(np.nanmean)
    month_diel_clim_25th = grouped_by_hour.apply(lambda x: np.nanpercentile(x, 25))
    month_diel_clim_75th = grouped_by_hour.apply(lambda x: np.nanpercentile(x, 75))
    return month_diel_clim_mean,month_diel_clim_25th,month_diel_clim_75th


def est_yearly_month_diel_mean(var_ser, n_mn, year_str):
    month_diel_year_mean = []
    
    for year in year_str:
        # Filter the data for the specified year and month
        var_year = var_ser[(var_ser.index.year == year) & (var_ser.index.month == n_mn)]

        # Group by hour and compute the mean for each hour
        month_diel_year_mean_t = var_year.groupby(var_year.index.hour).mean()

        # Append the result for the current year to the list
        month_diel_year_mean.append(month_diel_year_mean_t)
    
    return month_diel_year_mean




def plot_monthly_diel_plot_clim_year(dfv_new, var_str, year_str, mon_sel, var_label,
                                        x_axis_label,
                                        sub_label_str,
                        plot_name,  y_lbl_frmt,y_lim_str, color_str):


    ###  selected number of months to be plotted
    ### mon_sel is a list of 2 numbers denoting months
    num_months = (mon_sel[1] - mon_sel[0]) + 1

    '''
    max height: 54 picas / 9” / 22.5 cm

    1 column wide (20.5 picas / 3.42” / 8.7 cm)
    1.5 columns wide (27 picas / 4.5” / 11.4 cm)
    2 columns wide (42.125 picas / 7” / 17.8 cm)
    '''
    ### set the size of the plot based on no of months and variables
    plt.rcParams['figure.figsize'] = [7.00, 8.2]
    

    ### define plot layout
    fig = plt.figure()
    gs = fig.add_gridspec(len(var_str), num_months, wspace=0.00, left=0.00, right=0.98, hspace=0.05)
    ax = gs.subplots(sharex=False, sharey='row')

    plt.rcParams["font.family"] = 'sans-serif'
    plt.rcParams["font.serif"] = 'Helvetica'
    plt.rcParams['font.size'] = 12
    plt.rcParams['figure.dpi'] = 1200
    plt.rcParams['lines.linewidth'] = 2.0
    plt.rcParams['axes.linewidth'] = 1.0
    

    plt.rc('legend', fontsize=11)
    plt.rc('axes', labelsize=11)
    plt.rc('xtick', labelsize=12)
    plt.rc('ytick', labelsize=12)
    plt.rc('lines', marker='',
        markersize=4, markeredgewidth=0.8)

    plt.rcParams['figure.constrained_layout.use'] = False
    params = {'mathtext.default': 'regular'}          
    plt.rcParams.update(params)

    ##### 
    ### Define line styles
    line_styles = [ '-', '-','--']

    ###Define markers for each line
    markers = ['o', 'x', '^']

    ### Define linewidths for each line
    linewidths = [1.7, 1.9, 2.1]


    ## iterate for variables in the list
    for n_vr in np.arange(len(var_str)):

        ### y axis label and formatting 
        ax[n_vr, 0].set_ylabel(var_label[n_vr])
        ax[n_vr, 0].yaxis.set_major_formatter(FormatStrFormatter(y_lbl_frmt[n_vr]))
        ax[n_vr, 0].set_ylim(y_lim_str[n_vr])

        # ### subplot label..A,B,C...
        # ax[n_vr,0].text(-0.4, 1.14, sub_label_str[n_vr], 
        #                 horizontalalignment='left',fontsize = 9,
        #     verticalalignment='top', transform=ax[n_vr,0].transAxes, color='k')



        ##### subset series for each variable
        var_series = dfv_new[var_str[n_vr]]
        ### iterate for selected months
        for n_mn in range(mon_sel[0],mon_sel[1]+1):

            ###plot clim diel
            month_diel_clim_out = est_clim_month_diel_mean_25_75th(var_series,n_mn,2017)
            ###plot climatology
            ax[n_vr,n_mn- mon_sel[0]].plot(month_diel_clim_out[0], 
                                           label='2013-17', color='k',
                            linestyle='--')

            ax[n_vr,n_mn- mon_sel[0]].fill_between(month_diel_clim_out[0].index,
                                    month_diel_clim_out[1], 
                                    month_diel_clim_out[2], color='#D5D8DC')

            ## plot yearly diel
            month_diel_yearly_out = est_yearly_month_diel_mean(var_series,n_mn,year_str)
            for n_yr in np.arange(len(year_str)):
            ###plot monthly diel variation
                ax[n_vr,n_mn - mon_sel[0]].plot(month_diel_yearly_out[n_yr], 
                                    label=year_str[n_yr], color=color_str[n_yr],
                                linestyle=line_styles[n_yr], marker = markers[n_yr],
                                markevery=2,
                                linewidth=linewidths[n_yr])
                
            ### plot zero line
            if (var_str[n_vr] == "COS_flux"):    
                ax[n_vr,n_mn - mon_sel[0]].axhline(y=0,  color='grey',
                                linestyle=':', linewidth=0.8)
        
            ### Adjust x ticks 
            ax[n_vr,n_mn - mon_sel[0]].tick_params(direction="in", 
                                        length=4, width=0.5, color="k")
            x_locator = FixedLocator([6,12,18])
            ax[n_vr,n_mn- mon_sel[0]].xaxis.set_major_locator(x_locator)


            
    ##### x-axis label postioning
    ax[-1, 1].text(0.42, -0.26, x_axis_label, horizontalalignment='left',
                            verticalalignment='center',
                        transform=ax[-1, 1].transAxes, color='k')
   
    

     ### DISPLAY month list ON TOP  
    for n_mn in range(mon_sel[0],mon_sel[1]+1):    
        ax[0,n_mn - mon_sel[0]].text(0.44, 1.08, 
                            calendar.month_name[n_mn][0:3],
                            horizontalalignment='left',
                            verticalalignment='center',
                        transform=ax[0, n_mn - mon_sel[0]].transAxes, color='k')

    legend_pos_str = [-1,-1]

#### legend location
   
    ax[legend_pos_str[0],
    legend_pos_str[1]].legend(ncol=4, bbox_to_anchor = [0.30,-0.35])        

    plt.savefig(plot_name,format='pdf', bbox_inches='tight', dpi=1200)
    plt.show()

def binned_median_correl(x_series,y_series,bin_int):
    '''
    same as above but calculates binned median instead of mean
    input: x and y variables alongwith bin interval

    output: x binned avergage, y binned average, 
    y25th percentile and y75th percentile
    no of points in each bin. generally equal since binned based on 
    percentile interval of x variable

    dt.28.9.23
    '''
    x_series_cc = x_series[(x_series.isna()!= 1) & (y_series.isna()!= 1)].values
    y_series_cc = y_series[(x_series.isna()!= 1) & (y_series.isna()!= 1)].values

    x_bins = np.percentile(x_series_cc,[np.arange(0,101,bin_int)])[0]
    x_inds = np.digitize(x_series_cc, x_bins)

    x_series_bin_median = [0] * (len(x_bins))
    y_series_bin_median = [0] * (len(x_bins))
    y_series_bin_25th = [0] * (len(x_bins))
    y_series_bin_75th = [0] * (len(x_bins))
    series_bin_count = [0] * (len(x_bins))


    for x_bin_idx in range(0, (len(x_bins))):
        x_series_bin_median[x_bin_idx] = np.nanmedian(x_series_cc[x_inds == x_bin_idx])
        y_series_bin_median[x_bin_idx] = np.nanmedian(y_series_cc[x_inds == x_bin_idx])
        y_series_bin_25th[x_bin_idx] = np.nanquantile(y_series_cc[x_inds == x_bin_idx],0.25)
        y_series_bin_75th[x_bin_idx] = np.nanquantile(y_series_cc[x_inds == x_bin_idx],0.75)
        series_bin_count[x_bin_idx] = np.sum(x_inds == x_bin_idx) 


    print(series_bin_count)
    return x_series_bin_median,y_series_bin_median,y_series_bin_25th,y_series_bin_75th,series_bin_count


def scatter_and_linear_fit(data_df,x_var,y_var):
    '''
        update : 22.06.2024
        added percentile function to rule out outliers in x-variable while 
        drawing fit line.
    '''
    
    from scipy.optimize import curve_fit

    data_df = data_df[[x_var,y_var]].dropna()
    x_data = data_df[x_var]
    y_data = data_df[y_var]
    # Define the function to fit (you can define your own function)
    def func(x, a, b):
        return a + (b * x)
    
     # Perform the curve fit
    params, covariance = curve_fit(func, x_data, y_data, maxfev=2000, method='lm')

    # Extract the optimized parameters
    a_fit, b_fit = params

    x_fit_array = np.linspace(np.percentile(x_data,2),np.percentile(x_data,95),50)
    

    # Create a fitted curve based on the optimized parameters
    y_fit_array = func(x_fit_array, a_fit, b_fit)
    return  a_fit, b_fit,x_fit_array,y_fit_array,x_data,y_data

def scatter_and_linear_fit_ser(x_data, y_data):
    '''
    update : 28.04.2025
       
    Performs a linear fit, calculates R², and prepares data for plotting.

    Parameters:
    -----------
    x_data : pandas.Series
    y_data : pandas.Series

    Returns:
    --------
    a_fit : float
        Intercept of the fitted line.
    b_fit : float
        Slope of the fitted line.
    r_squared : float
        Coefficient of determination (goodness of fit).
    x_fit_array : np.ndarray
        X values for plotting the fit line.
    y_fit_array : np.ndarray
        Corresponding fitted Y values.
    x_data_cc : pandas.Series
        Filtered x-values (common index).
    y_data_cc : pandas.Series
        Filtered y-values (common index).
    '''
    
    import numpy as np
    from scipy.optimize import curve_fit

    # Align x_data and y_data by common indices
    id_cc = x_data.index.intersection(y_data.index)
    x_data_cc = x_data[id_cc]
    y_data_cc = y_data[id_cc]
        
    # Remove rows where either x_data_cc or y_data_cc has NaN
    valid_mask = ~(x_data_cc.isna() | y_data_cc.isna())
    x_data_cc = x_data_cc[valid_mask]
    y_data_cc = y_data_cc[valid_mask]

    # Define linear function to fit
    def func(x, a, b):
        return a + (b * x)
    
    # Perform the curve fit
    params, covariance = curve_fit(func, x_data_cc, y_data_cc, maxfev=2000, method='lm')

    # Extract the optimized parameters
    a_fit, b_fit = params

    # Predict using the fitted model
    y_pred = func(x_data_cc, a_fit, b_fit)

    # Calculate R²
    ss_res = np.sum((y_data_cc - y_pred) ** 2)
    ss_tot = np.sum((y_data_cc - np.mean(y_data_cc)) ** 2)
    r_squared = 1 - (ss_res / ss_tot)

    # Generate data points for the fitted line
    x_fit_array = np.linspace(np.percentile(x_data_cc, 2), np.percentile(x_data_cc, 95), 50)
    y_fit_array = func(x_fit_array, a_fit, b_fit)

    return a_fit, b_fit, r_squared, x_fit_array, y_fit_array, x_data_cc, y_data_cc



def plot_fit_from_scatter_and_linear_fit_ser(a_fit, b_fit, r_squared, x_fit_array, y_fit_array, x_data_cc, y_data_cc,
                                             title="Scatter with Linear Fit", xlabel="X", ylabel="Y",
                                             cmap='viridis',ax=None):
    '''
    Plot scatter with point density and linear fit line using outputs from scatter_and_linear_fit_ser.

    Parameters:
    -----------
    a_fit : float
        Intercept of the fit.
    b_fit : float
        Slope of the fit.
    r_squared : float
        Coefficient of determination.
    x_fit_array : np.ndarray
        X values for fitted line.
    y_fit_array : np.ndarray
        Fitted Y values.
    x_data_cc : pandas.Series
        Filtered X values.
    y_data_cc : pandas.Series
        Filtered Y values.
    title : str, optional
        Title for the plot.
    xlabel : str, optional
        Label for x-axis.
    ylabel : str, optional
        Label for y-axis.
    cmap : str, optional
        Matplotlib colormap to use for density.
    '''

    from scipy.stats import gaussian_kde

    # Stack the x and y for density calculation
    xy = np.vstack([x_data_cc, y_data_cc])
    density = gaussian_kde(xy)(xy)

    # Sort points by density, so that densest points are plotted last
    idx = density.argsort()
    x_data_sorted = x_data_cc.values[idx]
    y_data_sorted = y_data_cc.values[idx]
    density_sorted = density[idx]

    if ax is None:
        fig, ax = plt.subplots()
    
    # Scatter plot with density coloring
    scatter = ax.scatter(x_data_sorted, y_data_sorted, c=density_sorted, cmap=cmap, s=3, alpha=0.7, label='Data Density')
    
    # Plot fitted line
    ax.plot(x_fit_array, y_fit_array, color='red', lw=0.4, label=f'y = {a_fit:.2f} + {b_fit:.2f}x\n$R^2$ = {r_squared:.3f}')
    
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    
    # Add colorbar for density
    cbar = plt.colorbar(scatter)
    cbar.set_label('Point Density')

    plt.legend()
    return ax


def plot_diurnal(df, variables, months, years):
    """
    Plot diurnal plots from a dataframe indexed in datetime64 format.
    
    Parameters:
    df (pd.DataFrame): DataFrame indexed in datetime64 format.
    variables (list): List of variable names to plot.
    months (list): List of months to include in the plot.
    years (list): List of years to include in the plot.
    """
    
    # Filter the dataframe based on the specified months and years
    df_filtered = df[(df.index.month.isin(months)) & (df.index.year.isin(years))]
    
    # Create a new column for the hour of the day
    df_filtered.loc[:,'hour'] = df_filtered.index.hour
    
    # Refined plot parameters for Nature Communications style
    plt.rcParams["font.family"] = 'Arial'
    plt.rcParams["font.size"] = 8
    plt.rcParams['figure.dpi'] = 300
    plt.rcParams['lines.linewidth'] = 1.0
    plt.rcParams['axes.linewidth'] = 0.8


    plt.rc('legend', fontsize=8, loc='best', frameon=False)
    plt.rc('axes', labelsize=10, titlesize=10)
    plt.rc('xtick', labelsize=8)
    plt.rc('ytick', labelsize=8)
    plt.rc('lines', marker='o', markersize=4, markerfacecolor='white', markeredgewidth=0.8)

    plt.rcParams['figure.constrained_layout.use'] = True
    params = {'mathtext.default': 'regular'}          
    plt.rcParams.update(params)

    # Initialize the plot
    fig, ax = plt.subplots(figsize=(3.54, 2.5)) # Adjust to the column width of Nature Communications


    
    # Plot diurnal plots for each variable
    for var in variables:
        df_grouped = df_filtered.groupby('hour')[var]
        mean_values = df_grouped.mean()
        percentile_25 = df_grouped.quantile(0.25)
        percentile_75 = df_grouped.quantile(0.75)
        
        plt.plot(mean_values.index, mean_values.values, marker='o', label=var)
        plt.fill_between(mean_values.index, percentile_25, percentile_75, alpha=0.3)
    
    # Customize the plot
    plt.xlabel('Hour of the Day')
    plt.ylabel('Value')
    plt.title('Diurnal Plot')
    plt.legend()
    plt.show()





def load_pickle(pickledir,file_name):
    # Provide an absolute path to your pickles folder
    picklepath = pickledir+file_name
   
    try:
        with open(picklepath, 'rb') as file:
            data = pickle.load(file)
        return data
    except FileNotFoundError:
        print(f"File {file_name} not found. Skipping...")
        return None

def plot_single_pickle_FFP_COS(xx, yy, FFP_flux_out, xxr_out, yyr_out,count,
                               xlim_range=[-200, 200], ylim_range=[-200, 200],
                               range_val=[-30, 30], cmap=None, axs=None):
    # If ax is not provided, create a new figure and axis
    if axs is None:
        fig, ax = plt.subplots()
    else:
        ax=axs

    # Normalize the color scale for the contour plot
    norm = mc.Normalize(range_val[0], range_val[1])
    pcm = ax.contourf(xx, yy, FFP_flux_out, cmap=cmap, norm=norm)

    # Set labels and limits
    ax.set_xlabel('x (m)')
    ax.set_ylabel('y (m)')
    ax.set_xlim(xlim_range)
    ax.set_ylim(ylim_range)

    ax.text(0.02, 0.88, f"n = {count}", transform=ax.transAxes)

    # Plot contour lines for xxr and yyr
    ax.plot(xxr_out[0], yyr_out[0], linestyle='--', color='k', label='50%')

    if xxr_out[1]  is not None:
        ax.plot(xxr_out[1], yyr_out[1], linestyle=':', color='k', label='80%')

    # Add legend
    ax.legend()

    # Add colorbar
    if axs is None:
        fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), ax=ax, orientation="vertical", label="$F_{COS}$  $[pmol\\;m^{-2} s^{-1}]$")
        # Show the plot if ax is None (standalone plot)
      
        plt.show()
    # Return the axis for further use in multi-subplot cases
    return ax



# Function to plot multiple years in a grid
## chnged for paper. only 3 panels
def plot_multiple_years_COS_pos_neg(years,pickledir, file_template,plotpath, 
                        xlim_range, ylim_range, 
                        range_val,sub_label=None):


    plt.rcParams["font.family"] = 'sans-serif'
    plt.rcParams["font.serif"] = 'Helvetica'
    plt.rcParams['font.size'] = 10
    plt.rcParams['figure.dpi'] = 1200
    plt.rcParams['lines.linewidth'] = 1.4
    plt.rcParams['axes.linewidth'] = 0.6


    plt.rc('legend', fontsize=9)
    plt.rc('axes', labelsize=9)
    plt.rc('axes', titlesize=9)
    plt.rc('xtick', labelsize=9)
    plt.rc('ytick', labelsize=9)
    plt.rc('lines', marker=' ',
            markersize=6.6, markerfacecolor='none', markeredgewidth=0.6)

    plt.rcParams['figure.constrained_layout.use'] = False
    params = {'mathtext.default': 'regular'}          
    plt.rcParams.update(params)


    '''
    max height: 54 picas / 9” / 22.5 cm

    1 column wide (20.5 picas / 3.42” / 8.7 cm)
    1.5 columns wide (27 picas / 4.5” / 11.4 cm)
    2 columns wide (42.125 picas / 7” / 17.8 cm)
    '''
    


    n_years = len(years)
    ncols = 3  # Number of columns in the grid
    nrows = (n_years + 1) // ncols  # Adjusting number of rows based on years
    
    fig, axes = plt.subplots(nrows, ncols, 
                             figsize=(7.0, 2.2),
                             sharex=True, sharey=True)
    axes = axes.ravel()  # Flatten the 2D array of axes for easier indexing

    # Normalize for color scale
    norm = mc.Normalize(vmin=range_val[0], vmax=range_val[1])
    cmap = "YlGn"
    
    for i, year in enumerate(years):
        # Load data for each year
        data = load_pickle(pickledir,file_template.format(year))
        xx_day, yy_day, FFP_flux_day, xxr_day, yyr_day,count = data
        
        # Plot each year's data in its corresponding subplot
        ax = axes[i]
        plot_single_pickle_FFP_COS(xx_day, yy_day, FFP_flux_day,
                                    xxr_day, yyr_day, count,
                                   xlim_range=xlim_range, ylim_range=ylim_range,
                                   range_val=range_val, cmap=cmap,axs=ax)
        ax.set_title(f'{year}')
        # Collect legend handles and labels from the first plot (they are the same for all)
        if i == 0:
            handles, labels = ax.get_legend_handles_labels()

        # Disable legends in individual plots
        ax.get_legend().remove()
    
    # Remove any unused subplots if the number of years is odd
    for j in range(i + 1, nrows * ncols):
        fig.delaxes(axes[j])

     # Adjust layout to leave space for colorbar
    plt.tight_layout(rect=[0.22, 0, 1.0, 0.98])  
   
                        
    # Create a colorbar axis to span all plots
    ## Position: [left, bottom, width, height]
    cbar_ax = fig.add_axes([0.32, 0.00, 0.5, 0.02])  
    fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), cax=cbar_ax, 
                 orientation='horizontal',
                 label="$F_{COS}$  $[pmol\\;m^{-2} s^{-1}]$")
    
    # Add the common legend
    fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.92, 0.06), ncol=1)
    plt.text(-0.16, 41.,sub_label, transform=plt.gca().transAxes,
                 fontsize=16, fontweight = 'bold')

    ## save the plot   

    # plt.savefig(plotpath,bbox_inches='tight')

    plt.savefig(plotpath, bbox_inches='tight', dpi=1200)

    plt.show()


# Function to plot multiple years in a grid
## chnged for paper. only 3 panels
def plot_multiple_years_COS(years,pickledir, file_template,plotdir, plot_name, 
                        xlim_range, ylim_range, 
                        range_val,sub_label=None):


    plt.rcParams["font.family"] = 'sans-serif'
    plt.rcParams["font.serif"] = 'Helvetica'
    plt.rcParams['font.size'] = 10
    plt.rcParams['figure.dpi'] = 1200
    plt.rcParams['lines.linewidth'] = 1.4
    plt.rcParams['axes.linewidth'] = 0.6


    plt.rc('legend', fontsize=9)
    plt.rc('axes', labelsize=9)
    plt.rc('axes', titlesize=9)
    plt.rc('xtick', labelsize=9)
    plt.rc('ytick', labelsize=9)
    plt.rc('lines', marker=' ',
            markersize=6.6, markerfacecolor='none', markeredgewidth=0.6)

    plt.rcParams['figure.constrained_layout.use'] = False
    params = {'mathtext.default': 'regular'}          
    plt.rcParams.update(params)


    '''
    max height: 54 picas / 9” / 22.5 cm

    1 column wide (20.5 picas / 3.42” / 8.7 cm)
    1.5 columns wide (27 picas / 4.5” / 11.4 cm)
    2 columns wide (42.125 picas / 7” / 17.8 cm)
    '''
    


    n_years = len(years)
    ncols = 3  # Number of columns in the grid
    nrows = (n_years + 1) // ncols  # Adjusting number of rows based on years
    
    fig, axes = plt.subplots(nrows, ncols, 
                             figsize=(7.0, 2.4),
                             sharex=True, sharey=True)
    axes = axes.ravel()  # Flatten the 2D array of axes for easier indexing

    # Normalize for color scale
    norm = mc.Normalize(vmin=range_val[0], vmax=range_val[1])
    cmap = "coolwarm"
    
    for i, year in enumerate(years):
        # Load data for each year
        data = load_pickle(pickledir,file_template.format(year))
        xx_day, yy_day, FFP_flux_day, xxr_day, yyr_day,count = data
        
        # Plot each year's data in its corresponding subplot
        ax = axes[i]
        plot_single_pickle_FFP_COS(xx_day, yy_day, FFP_flux_day,
                                    xxr_day, yyr_day, 
                                   xlim_range=xlim_range, ylim_range=ylim_range,
                                   range_val=range_val, cmap=cmap,axs=ax)
        ax.set_title(f'{year}')
        # Collect legend handles and labels from the first plot (they are the same for all)
        if i == 0:
            handles, labels = ax.get_legend_handles_labels()

        # Disable legends in individual plots
        ax.get_legend().remove()
    
    # Remove any unused subplots if the number of years is odd
    for j in range(i + 1, nrows * ncols):
        fig.delaxes(axes[j])

     # Adjust layout to leave space for colorbar
    plt.tight_layout(rect=[0.22, 0, 1.0, 0.94])  
   
                        
    # Create a colorbar axis to span all plots
    ## Position: [left, bottom, width, height]
    cbar_ax = fig.add_axes([0.32, 0.00, 0.5, 0.02])  
    fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), cax=cbar_ax, 
                 orientation='horizontal',
                 label="$F_{COS}$  $[pmol\\;m^{-2} s^{-1}]$")
    
    # Add the common legend
    fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.92, 0.06), ncol=1)
    plt.text(-0.16, 41.,sub_label, transform=plt.gca().transAxes,
                 fontsize=16, fontweight = 'bold')

    ## save the plot   
    plotpath = plotdir/plot_name
    plotpath = plotpath.resolve()
    plt.savefig(plotpath,bbox_inches='tight')
    plt.show()




def calculate_25th(data):
    return np.nanquantile(data, q=0.25)

def calculate_75th(data):
    return np.nanquantile(data, q=0.75)

def alphabet_numbering(number):
    number = number+0
    if number < 0:
        print("Input must be a positive integer.")
        return
    
    alphabet = 'abcdefghijklMNOPQRS'
    output_alpha = alphabet[number] + ""
   
    return output_alpha


def calc_moving_avg(dfv_new,variable):

    ### estimate climatologicla rolling mean and 25,75 percentiles
    dfv_clim = dfv_new[(dfv_new.index.year < 2020)]
    var_clim_mean = dfv_clim.groupby(dfv_clim.index.dayofyear)[variable].apply(np.nanmean)
    var_clim_25 = dfv_clim.groupby(dfv_clim.index.dayofyear)[variable].apply(calculate_25th)
    var_clim_75 = dfv_clim.groupby(dfv_clim.index.dayofyear)[variable].apply(calculate_75th)


    var_clim_mean_rolling = var_clim_mean.rolling(window=30,
                                                min_periods=10).apply(np.nanmean)
    
    var_clim_25_rolling = var_clim_25.rolling(window=30,
                                                min_periods=10).apply(np.nanmean)

    var_clim_75_rolling = var_clim_75.rolling(window=30,
                                                min_periods=10).apply(np.nanmean)


    #### estimate rolling avg for year 2020,2021,2022
    month_avg_2020 = dfv_new[variable][(dfv_new.index.year == 2020)].rolling(window='30D',min_periods=10).apply(np.nanmean)
    month_avg_2021 = dfv_new[variable][(dfv_new.index.year == 2021)].rolling(window='30D',min_periods=10).apply(np.nanmean)
    month_avg_2022 = dfv_new[variable][(dfv_new.index.year == 2022)].rolling(window='30D',min_periods=10).apply(np.nanmean)
    
    
    return var_clim_mean_rolling.index, var_clim_mean_rolling,var_clim_25_rolling, \
                var_clim_75_rolling,month_avg_2020,month_avg_2021,month_avg_2022


def calc_cumulative_monthly(dfv_new, variable):

    #### Group data by year and month
    monthly_cumsum = dfv_new.groupby([dfv_new.index.year, dfv_new.index.month])[variable].cumsum()*30

    monthly_cumsum_clim = monthly_cumsum[(monthly_cumsum.index.year < 2020)]
    # last_monthly_cumsum_clim = monthly_cumsum_clim.groupby(monthly_cumsum_clim.index.month).last().values
    last_monthly_cumsum_clim = monthly_cumsum_clim.groupby([monthly_cumsum_clim.index.year, monthly_cumsum_clim.index.month]).last().values

    ### monthly cumsum mean for 2013-2019
    last_monthly_cumsum_clim_reshape = last_monthly_cumsum_clim.reshape(7, 12)
    last_monthly_cumsum_clim_reshape_t = last_monthly_cumsum_clim_reshape.T
    clim_monthly_cumsum_mean = np.nanmean(last_monthly_cumsum_clim_reshape_t,axis=1)



    ### monthly cumsum  for each year from 2020-2022
    monthly_cumsum_2020 = monthly_cumsum[(monthly_cumsum.index.year == 2020)]
    last_monthly_cumsum_2020 = monthly_cumsum_2020.groupby(monthly_cumsum_2020.index.month).last().values

    monthly_cumsum_2021 = monthly_cumsum[(monthly_cumsum.index.year == 2021)]
    last_monthly_cumsum_2021 = monthly_cumsum_2021.groupby(monthly_cumsum_2021.index.month).last().values

    monthly_cumsum_2022 = monthly_cumsum[(monthly_cumsum.index.year == 2022)]
    last_monthly_cumsum_2022 = monthly_cumsum_2022.groupby(monthly_cumsum_2022.index.month).last().values


    ##### Calculate index based on month
    variable_index = np.arange(1,13)


    return variable_index,clim_monthly_cumsum_mean,last_monthly_cumsum_2020,last_monthly_cumsum_2021,last_monthly_cumsum_2022






def calc_cumulative_yearly(dfv_new, variable):

    variable_index = dfv_new[variable][dfv_new.index.year == 2019].cumsum().index.dayofyear.values

    # Calculate cumulative sums for each year
    variable_2019_CS = dfv_new[variable][dfv_new.index.year == 2019].cumsum().values
    variable_2018_CS = dfv_new[variable][dfv_new.index.year == 2018].cumsum().values
    variable_2017_CS = dfv_new[variable][dfv_new.index.year == 2017].cumsum().values
    variable_2016_CS = dfv_new[variable][dfv_new.index.year == 2016].cumsum()[:-48].values
    variable_2015_CS = dfv_new[variable][dfv_new.index.year == 2015].cumsum().values
    variable_2014_CS = dfv_new[variable][dfv_new.index.year == 2014].cumsum().values
    variable_2013_CS = dfv_new[variable][dfv_new.index.year == 2013].cumsum().values
    

    # Convert cumulative sums to arrays and concatenate them
    variable_clim_CS = [variable_2013_CS, variable_2014_CS, variable_2015_CS,
                                 variable_2016_CS, variable_2017_CS, variable_2018_CS, 
                                 variable_2019_CS]

    # Calculate mean along axis 0
    variable_clim_CS_mean = np.nanmedian(variable_clim_CS, axis=0)

    # Calculate cumulative sums for each year post 2020
    variable_2020_CS = dfv_new[variable][dfv_new.index.year == 2020].cumsum()[:-48].values
    variable_2021_CS = dfv_new[variable][dfv_new.index.year == 2021].cumsum().values
    variable_2022_CS = dfv_new[variable][dfv_new.index.year == 2022].cumsum().values

    return variable_index, variable_clim_CS_mean, variable_2020_CS, variable_2021_CS, variable_2022_CS



def moving_average_cumulative_climatology_subplots(dfv_new, variables, year_str, var_label,
                        plot_name, color_str, alp_num):
    '''
    Plot moving average cumulative climatology subplots.

    Parameters:
    - dfv_new: DataFrame with variables as columns, datetime index in 30min intervals
    - variables: List of variable names
    - year_str: Years to be plotted as single lines
    - var_label: Label for the variable being plotted
    - plot_name: Name for the plot file. Use "dont_save" to show the plot without saving.
    - color_str: Corresponding color hex codes for each year
    - alp_num: Integer to offset the alphabetical labels on the sub-plots
    '''

    plt.rcParams["font.family"] = 'sans-serif'
    plt.rcParams["font.serif"] = 'Helvetica'
    plt.rcParams['font.size'] = 9
    plt.rcParams['figure.dpi'] = 500
    plt.rcParams['lines.linewidth'] = 2.4
    plt.rcParams['axes.linewidth'] = 0.6



    plt.rc('legend', fontsize=8)
    plt.rc('axes', labelsize=8)
    plt.rc('xtick', labelsize=8)
    plt.rc('ytick', labelsize=8)
    plt.rc('lines', marker=' ',
            markersize=6.6, markerfacecolor='none', markeredgewidth=0.6)

    plt.rcParams['figure.constrained_layout.use'] = False
    params = {'mathtext.default': 'regular'}          
    plt.rcParams.update(params)


    '''
    max height: 54 picas / 9” / 22.5 cm

    1 column wide (20.5 picas / 3.42” / 8.7 cm)
    1.5 columns wide (27 picas / 4.5” / 11.4 cm)
    2 columns wide (42.125 picas / 7” / 17.8 cm)
    '''

   
    num_variables = len(variables)
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 
              'Oct', 'Nov', 'Dec']

    fig, ax = plt.subplots(3, 2, figsize=(6.8, 5.4), sharex=False, sharey=False,
                           gridspec_kw={'wspace': 0.22, 'left': 0.02, 'right': 0.98, 'hspace': 0.18})

    for n_col, axis in zip(np.arange(num_variables), ax.flat):
        sublabel_txt = alphabet_numbering(n_col + alp_num)  # Assuming alphabet_numbering() generates sublabels

        if (variables[n_col] != "precip_acc"):
            #### avoiding rolling mean for precip
            ##### estimate rolling mean
            clim_index, clim_mean, clim_25,clim_75,avg_2020,avg_2021,avg_2022 = calc_moving_avg(dfv_new,variables[n_col])
            ### plot climatology rolling mean       
            ax.flat[n_col].fill_between(clim_index, 
                                clim_25, clim_75, 
                                color = '#D5D8DC')
            ax.flat[n_col].plot(clim_index, clim_mean,
                            label = '2013-17', color = 'k',
                    linestyle = '-',linewidth = 1.6)
            ##### plot yearly rolling mean
            ax.flat[n_col].plot(avg_2020.index.dayofyear,avg_2020, label = '2020', color = color_str[0],
                    linestyle = '-',linewidth = 1.6)
            ax.flat[n_col].plot(avg_2021.index.dayofyear,avg_2021, label = '2021', color = color_str[1],
                    linestyle = '-',linewidth = 1.6)
            ax.flat[n_col].plot(avg_2022.index.dayofyear,avg_2022, label = '2022', color = color_str[2],
                    linestyle = '-',linewidth = 1.6)
            

                ## leave some space from margin for posterity
            ax.flat[n_col].set_xlim(-3,368)
            ## manually add ticks for months    
            ax.flat[n_col].set_xticks(np.linspace(0,365,12), months)
   

#####################################################################################
            ### bar plot
        if(variables[n_col] == "precip_acc") :
            clim_index,clim_cumsum,cumsum_2020,cumsum_2021,cumsum_2022 = calc_cumulative_monthly(dfv_new,variables[n_col])
            
            # Define the width of each bar
            bar_width = 0.2

            # Create x-coordinates for each set of bars
            x_clim = clim_index - 1.5 * bar_width
            x_2020 = clim_index - 0.5 * bar_width
            x_2021 = clim_index + 0.5 * bar_width
            x_2022 = clim_index + 1.5 * bar_width

            # Plot the bars
            ax.flat[n_col].bar(x_clim, clim_cumsum, width=bar_width,
                                label='2013-17',color='grey')
            ax.flat[n_col].bar(x_2020, cumsum_2020, width=bar_width, 
                               label='2020',color = color_str[0])
            ax.flat[n_col].bar(x_2021, cumsum_2021, width=bar_width, 
                               label='2021',color = color_str[1])
            ax.flat[n_col].bar(x_2022, cumsum_2022, width=bar_width, 
                               label='2022',color = color_str[2])
                
            ax.flat[n_col].set_xlim(0.5,12.5)
            ## manually add ticks for months    
            ax.flat[n_col].set_xticks(np.linspace(1,12,12), months)
        #################################################################################

        ### set tick properties
        ax.flat[n_col].tick_params(axis='x', which='both', size=3)
        ### subplot labels ..A,B,C
        ax.flat[n_col].text(-0.16, 0.99,
                sublabel_txt, horizontalalignment='left',
                fontsize=12, fontweight = 560,
        verticalalignment='center', transform=ax.flat[n_col].transAxes,color='k')

        ### y label
        ax.flat[n_col].set_ylabel(var_label[n_col])
        ax.flat[5].legend(loc='best')

    if plot_name == "dont_save":
        plt.show()
    else:
        plt.savefig(plot_name, bbox_inches='tight', transparent=False, dpi=1200)
        plt.show()






def barplot_binned_variable(dataframes, var_name, bin_var, bin_range, labels, colors,
                         xlabel_var, ylabel_var, title_var, wd_var=0.6, bin_width=2,
                         label_str = 'a',
                        plot_name='bin_plot.eps',
                        fig_size_val = (6.81, 2.6),axs=None):
    """
    Creates a binned bar plot for a given variable with error bars and data point counts.

    Parameters:
    - dataframes (list): List of Pandas DataFrames corresponding to different years or conditions.
    - var_name (str): The dependent variable to plot (e.g., "NEE").
    - bin_var (str): The independent variable for binning (e.g., "Ta" for temperature).
    - bin_range (tuple): The range (min, max) for binning the independent variable.
    - labels (list): List of labels corresponding to each DataFrame (e.g., ["2020", "2021", "2022"]).
    - colors (list): List of colors for each dataset.
    - xlabel_var (str): Label for the x-axis.
    - ylabel_var (str): Label for the y-axis.
    - title_var (str): Title of the plot.
    - wd_var (float, optional): Bar width offset for visualization (default: 0.6).
    - bin_width (int, optional): Width of the bins (default: 2 units).

    Returns:
    - None (Displays a Matplotlib bar plot with standard deviations and data counts).
    """

    # Define bins
    xbins = np.arange(bin_range[0], bin_range[1] + bin_width, bin_width)
    # bin_labels = (xbins[:-1] + xbins[1:]) / 2  # Midpoints for x-axis labeling
    # Create bin labels as ranges
    bin_labels = [f"{int(start)}–{int(end)}" for start, end in zip(xbins[:-1], xbins[1:])]
    # Compute bin midpoints for numeric indexing
    bin_midpoints = (xbins[:-1] + xbins[1:]) / 2  
    
    
    binned_data = {}

    
    # Process each DataFrame
    for df, label in zip(dataframes, labels):
        if df.empty:
            print(f"Warning: DataFrame for {label} is empty. Skipping...")
            continue

        # Assign bin midpoints for numerical operations
        df["xbin"] = pd.cut(df[bin_var], bins=xbins, labels=bin_midpoints)
        
        # Group and compute stats
        binned_stats = df.groupby("xbin")[var_name].agg(["mean", "std", "count"])
        binned_data[label] = binned_stats

    # Matplotlib settings for Nature Communications-style plot
    plt.rcParams.update({
        "font.family": "Arial",
        "font.size": 8,
        "figure.dpi": 300,
        "lines.linewidth": 1.0,
        "axes.linewidth": 0.8,
        "legend.fontsize": 8,
        "legend.loc": "best",
        "legend.frameon": False,
        "axes.labelsize": 10,
        "axes.titlesize": 10,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "lines.marker": "o",
        "lines.markersize": 4,
        "lines.markerfacecolor": "white",
        "lines.markeredgewidth": 0.8,
        "figure.constrained_layout.use": True,
        "mathtext.default": "regular"
    })
        # If ax is not provided, create a new figure and axis
    if axs is None:
        fig, ax = plt.subplots(figsize=fig_size_val)  # Nature Communications width
    else:
        ax=axs
  

   
   # Dynamic offsets for bar positioning
    offsets = np.linspace(-wd_var-0.1, wd_var+0.1, len(dataframes))
    width = wd_var  

    # Plot bars
    for (label, data), offset, color in zip(binned_data.items(), offsets, colors):
        bars = ax.bar(
            data.index.astype(float) + offset, data["mean"], 
            yerr=data["std"], capsize=2, width=width, 
            color=color, edgecolor=color, alpha=0.8, label=label
        )

        # ###Add text labels for counts above bars
        # for bar, count in zip(bars, data["count"]):
        #     ax.text(bar.get_x() + bar.get_width() / 2,  0.05, 
        #             f"{int(count)}", ha="center", va="bottom", fontsize=8, color="black")

    # Labels and title
    # ax.text(-0.18, 0.96, label_str, transform=ax.transAxes,
    #              fontsize=14, fontweight = 560)
    
    
    ax.text(-0.08, 0.90, label_str, transform=ax.transAxes,


        fontsize=14, fontweight=560)

    

    ax.set_xlabel(xlabel_var)
    ax.set_ylabel(ylabel_var)
    ax.set_title(title_var)
    
    # Set correct x-axis labels
    ax.set_xticks(bin_midpoints)
    ax.set_xticklabels(bin_labels, rotation=45)  # Display as bin ranges
    
    ax.grid(axis="y", linestyle="--", alpha=0.5)

      # Add colorbar
    if axs is None:
        ax.legend(loc='upper left')
         # Save the figure
        plt.savefig(plot_name, bbox_inches='tight', dpi=1200)
        
        # Show plot
        plt.show()
    # Return the axis for further use in multi-subplot cases
    return ax
    

    
   


def plot_dual_series_yearly(data_series_1, data_series_2, labels, colors_1, colors_2,
                            xlabel_var, ylabel_var, title_var, wd_var=0.3, 
                            label_str='a', plot_name='bar_plot.eps'):
    """
    Creates a grouped bar plot for two different datasets across different years.

    Parameters:
    - data_series_1 (list): List of Pandas Series (first dataset, e.g., CO2 flux).
    - data_series_2 (list): List of Pandas Series (second dataset, e.g., ecosystem respiration).
    - labels (list): List of labels corresponding to each dataset (e.g., ["2020", "2021", "2022"]).
    - colors_1 (list): List of colors for the first dataset.
    - colors_2 (list): List of colors for the second dataset.
    - xlabel_var (str): Label for the x-axis.
    - ylabel_var (str): Label for the y-axis.
    - title_var (str): Title of the plot.
    - wd_var (float, optional): Bar width for visualization (default: 0.3).
    
    Returns:
    - None (Displays a Matplotlib bar plot with standard deviations and data counts).
    """

    yearly_stats_1 = []
    yearly_stats_2 = []
    
    for series_1, series_2, label in zip(data_series_1, data_series_2, labels):
        if series_1.empty or series_2.empty:
            print(f"Warning: Data for {label} is empty. Skipping...")
            continue

        # Ensure index is datetime
        series_1.index = pd.to_datetime(series_1.index)
        series_2.index = pd.to_datetime(series_2.index)

        # Aggregate to yearly mean, std, and count
        yearly_stats_1.append(series_1.agg(["mean", "std", "count"]))
        yearly_stats_2.append(series_2.agg(["mean", "std", "count"]))

    # Matplotlib settings
    plt.rcParams.update({
        "font.family": "Arial",
        "font.size": 8,
        "figure.dpi": 300,
        "axes.linewidth": 0.8,
        "legend.fontsize": 8,
        "axes.labelsize": 10,
        "axes.titlesize": 10,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "figure.constrained_layout.use": True
    })

    # Define figure size
    fig, ax = plt.subplots(figsize=(4, 2.6))  

    # Dynamic offsets for bar positioning
    offsets = np.linspace(-wd_var / 1.5, wd_var / 1.5, 2)  
    width = wd_var  

    x_positions = np.arange(len(labels))  # One position per year

    # Plot bars
    bars_1 = ax.bar(
        x_positions + offsets[0], [stat["mean"] for stat in yearly_stats_1], 
        yerr=[stat["std"] for stat in yearly_stats_1], capsize=2, width=width, 
        color=colors_1, edgecolor="black", alpha=0.8, label="Ecosystem"
    )

    bars_2 = ax.bar(
        x_positions + offsets[1], [stat["mean"] for stat in yearly_stats_2], 
        yerr=[stat["std"] for stat in yearly_stats_2], capsize=2, width=width, 
        color=colors_2, edgecolor="black", alpha=0.8, label= "Forest Floor"
    )

    # # Add text labels for counts above bars
    # for bar, stat in zip(bars_1, yearly_stats_1):
    #     ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05, 
    #             f"{int(stat['count'])}", ha="center", va="bottom", fontsize=8, color="black")

    # for bar, stat in zip(bars_2, yearly_stats_2):
    #     ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05, 
    #             f"{int(stat['count'])}", ha="center", va="bottom", fontsize=8, color="black")

    # Labels and title
    ax.set_xlabel(xlabel_var)
    ax.set_ylabel(ylabel_var)
    ax.set_title(title_var)

    # Set x-axis labels as years
    ax.set_xticks(x_positions)
    ax.set_xticklabels(labels)

    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend(loc='upper left')

    # Save the figure
    plt.savefig(plot_name, format='eps', bbox_inches='tight', dpi=600)
    
    # Show plot
    plt.show()



def plot_diel_compare_years(df, var_name, months, years,
                               var_ylabel='Value', var_title='Diurnal Plot',
                               label_str = 'a',
                               plot_name='diurnal_plot.eps'):
    """
    Plot diurnal plots from a dataframe indexed in datetime64 format.

    Parameters:
    df (pd.DataFrame): DataFrame indexed in datetime64 format.
    var_name (str): Variable name to plot.
    months (list): List of months to include in the plot.
    years (list): List of years to include in the plot.
    """
    color_str = ["#0672A7", "#BD0000", "#EA972B"]  # Colors for each year
    markers = ['o', 'x', '^']  # Markers for each year
    line_styles = [ '-', '-','--']  # Line styles for each year
    linewidths = [1.7, 1.9, 2.1]    # Line widths for each year

    # Filter the dataframe based on the specified months and years
    df_filtered = df[(df.index.month.isin(months)) & (df.index.year.isin(years))].copy()

    # Create a new column for the hour of the day
    df_filtered['hour'] = df_filtered.index.hour

    # Refined plot parameters for Nature Communications style
    plt.rcParams["font.family"] = 'Arial'
    plt.rcParams["font.size"] = 8
    plt.rcParams['figure.dpi'] = 300
    plt.rcParams['lines.linewidth'] = 1.0
    plt.rcParams['axes.linewidth'] = 0.8
    plt.rc('legend', fontsize=8, loc='best', frameon=False)
    plt.rc('axes', labelsize=10, titlesize=10)
    plt.rc('xtick', labelsize=8)
    plt.rc('ytick', labelsize=8)
    plt.rc('lines', marker='o', markersize=4, markerfacecolor='white', markeredgewidth=0.8)
    plt.rcParams['figure.constrained_layout.use'] = True
    plt.rcParams.update({'mathtext.default': 'regular'})

    # Initialize the plot
    fig, ax = plt.subplots(figsize=(3.54, 2.5))  # Adjust to the column width of Nature Communications

    # Plot diurnal plots for each year
    for yr_idx, yr in enumerate(years):
        df_year = df_filtered[df_filtered.index.year == yr]  # Filter by year
        df_grouped = df_year.groupby('hour')[var_name]  # Group by hour for the variable
        mean_values = df_grouped.mean()
        percentile_25 = df_grouped.quantile(0.25)
        percentile_75 = df_grouped.quantile(0.75)

        ax.plot(mean_values.index, mean_values.values, 
                linestyle=line_styles[yr_idx], marker=markers[yr_idx],
                markevery=2, linewidth=linewidths[yr_idx],
                 color=color_str[yr_idx], label=f"{yr}")
        ax.fill_between(mean_values.index, percentile_25, percentile_75, 
                        color=color_str[yr_idx], alpha=0.3)

    # Customize the plot
    ax.text(-0.18, 0.96, label_str, transform=ax.transAxes,
                 fontsize=14, fontweight = 560)
    ax.set_xlabel('Time of day, UTC + 2 [h]')
    ax.set_ylabel(var_ylabel)
    ax.set_title(var_title)
    ax.legend()
    ax.set_rasterized(True)
   

     # Save the figure
    plt.savefig(plot_name, format='eps', bbox_inches='tight', dpi=600)
    
    plt.show()



def plot_yearly_heatmap_flux(data_series, plot_name, year, range_val, var_label):
    plt.rcParams['figure.figsize'] = [8, 3.6]
    plt.rcParams["font.family"] = "Serif"
    plt.rcParams['font.size'] = '12.0'
    plt.rcParams['figure.dpi'] = 300
    plt.rcParams['lines.linewidth'] = 0.8
    plt.rcParams['figure.constrained_layout.use'] = True
    plt.rc('legend', fontsize=10)
    params = {'mathtext.default': 'regular'}
    plt.rcParams.update(params)

    idx = pd.date_range('01-01-' + str(year), '12-31-' + str(year), freq='30min')
    data_series = data_series.reindex(idx)
    data_series = data_series[:-1]

    day = data_series.index.dayofyear
    dates = data_series.index
    data_series = data_series.values.reshape(48, len(day.unique()), order="F")

    xgrid = np.arange(day.max() + 1) + 1
    ygrid = np.arange(49)

    fig, ax = plt.subplots(1)
    plt.tight_layout(rect=[0.2, 0, 1, 1])

    cbar_ax = fig.add_axes([1.01, 0.12, 0.01, 0.8])

    norm = mc.Normalize(range_val[0], range_val[1])

    pcm = ax.pcolormesh(xgrid, ygrid, data_series, cmap="bwr", norm=norm)
    ax.set_frame_on(False)

    cb = fig.colorbar(
        ScalarMappable(norm=norm, cmap="bwr"),
        cax=cbar_ax,
        orientation="vertical"
    )
    cb.set_label(var_label)

    ax.set_ylabel("Hours")
    ax.text(0.02, 0.85, year, transform=ax.transAxes, fontsize=11)

    myFmt = mdates.DateFormatter('%b')
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonthday=10))
    ax.xaxis.set_major_formatter(myFmt)

    hr_list = np.linspace(0, 24, 49)
    hr_list = [int(hr) for hr in hr_list]
    ax.set_yticks(range(len(hr_list)))
    ax.set_yticklabels([f'{hr:02}:00' for hr in hr_list])
    ax.yaxis.set_major_locator(plt.MaxNLocator(6))

    plt.savefig(plot_name, bbox_inches='tight', transparent=False)
    plt.show()

def plot_yearly_heatmap_conc(data_series,plot_name,year,range_val,var_label):
    plt.rcParams['figure.figsize'] = [3.9, 1.80]
    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams['font.size'] = '12.0'
    plt.rcParams['figure.dpi'] = 600
    plt.rcParams['lines.linewidth'] = 0.8
    plt.rcParams['figure.constrained_layout.use'] = True
    plt.rc('legend',fontsize=10)
    params = {'mathtext.default': 'regular'}          
    plt.rcParams.update(params)

      
    idx = pd.date_range('01-01-'+str(year), '12-31-'+str(year),freq='30min')
    data_series = data_series.reindex(idx)
    data_series = data_series[:-1]

    day = data_series.index.dayofyear
    dates = data_series.index
    data_series = data_series.values.reshape(48, len(day.unique()), order="F")

    # The outer + 1 ensures days start at 1, and not at 0.
    xgrid = np.arange(day.max() + 1) + 1
    # Hours start at 0, length 2
    ygrid = np.arange(49)

    fig = plt.figure()
    
    ax = fig.subplots(1)
    plt.tight_layout(rect=[0.4,0,1,1])
        
    cbar_ax = fig.add_axes([1.01, 0.18, 0.01, 0.76
                            ])

    # Create a normalizer that goes from minimum to maximum temperature
    norm = mc.Normalize(range_val[0],range_val[1])

    ax.pcolormesh(xgrid, ygrid, data_series,cmap="turbo",norm=norm)
    ax.set_frame_on(True) # remove all spines

    # Create the colorbar and set it to horizontal
    cb = fig.colorbar(
        ScalarMappable(norm=norm, cmap="turbo"), 
        cax=cbar_ax, # Pass the new axis
        orientation = "vertical"
    )
    cb.set_label(var_label)

    ax.set_ylabel("Hours")
    ax.text(0.02,0.85,year,transform = ax.transAxes)

    myFmt = mdates.DateFormatter('%b')
    ax.xaxis.set_major_formatter(myFmt)

    hr_list = np.linspace(0,24,49)
    hr_list = [int(hr_list) for hr_list in hr_list]
    ax.set_yticks([r for r in range(len(hr_list))],hr_list)
    ax.yaxis.set_major_locator(plt.MaxNLocator(6))

    plt.savefig(plotpath,bbox_inches='tight',transparent=False)
    plt.show()


