import time
import pandas as pd
import numpy as np


CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }

#Adding the the days and month to choose it

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) cities - name of the city to analyze
        (str) mon - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    
    # get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs
    
    city = input("choose the city that you want from(chicago, new york city, washington) : \n\n").lower()
    while city not in CITY_DATA.keys() :
        print("NOTE--> Check that you typed the city name correctly ...\n Type it again.. ")  
        city = input("choose the city that you want from(chicago, new york city, washington) : \n\n").lower()
    print("\n")

    # get user input for month (all, jan, feb, ... , jun)
    # make a dictionary for months

    MONTHS = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'all': 7}
    month = input("Choose the month you want with these abbreviations(jan,feb,mar,apr,jun,all) : \n\n").lower()
    
    while month not in MONTHS.keys():
            print("NOTE--> Check that you wrote the abbreviation correctly")
            month = input("Choose the month you want with these abbreviations(jan,feb,mar,apr,jun,all) : \n\n").lower()
    
    print("\n")
    
    # get user input for day of week (all, mon, tues, ... sun)
    # make a dictionary for days
    DAYS = {'monday': 1, 'tuesday': 2, 'wednesday': 3, 'thursday': 4, 'friday': 5, 'saturday': 6, 'sunday': 7, 'all': 8}
    print("'monday' \n'tuesday' \n'wednesday' \n'thursday' \n'friday' \n'saturday' \n'sunday' \n'all'")
    day = input("Choose the day you want form this list above : \n\n").lower()
    while day not in DAYS.keys() :
            print("NOTE-->Check that you wrote the abbreviation correctly\n")
            print("'monday' \n'tuesday' \n'wednesday' \n'thursday' \n'friday' \n'saturday' \n'sunday' \n'all'")
            day = input("Choose the day you want form this list above : \n\n").lower()
    
    print("\n")

    print('-#-'*40)
    return city,month,day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    # Used this from Practice 3
    # load data file into a dataframe
    df = pd.read_csv(CITY_DATA[city])

    # convert the Start Time column to datetime
    df['Start Time'] = pd.to_datetime(df['Start Time'])

    # extract month and day of week from Start Time to create new columns
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()

    # filter by month if applicable
    if month != 'all':
        # use the index of the months list to get the corresponding int
        months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun']
        month = months.index(month) + 1

        # filter by month to create the new dataframe
        df = df[df['month'] == month]

    # filter by day of week if applicable
    if day != 'all':
        
        # filter by day of week to create the new dataframe
        df = df[df['day_of_week'] == day.title()]

    return df

    #return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # display the most common month
    common_month = df['month'].mode()[0]
    print("There 's/'re {} most common day".format(common_month))

    
    # display the most common day of week
    common_day = df['day_of_week'].mode()[0]
    print("There 's/'re {} most common day".format(common_day))

    # display the most common start hour
    common_hour = df['Start Time'].dt.hour.mode()[0]
    print("There 's/'re {} most common hour".format(common_hour))
    print("\n")


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # display most commonly used start station
    common_start = df['Start Station'].mode()[0]
    print("({}) commom start station".format(common_start))

    # display most commonly used end station
    common_end = df['End Station'].mode()[0]
    print("({}) common end station".format(common_end))

    # display most frequent combination of start station and end station trip
    df['freq'] = df['Start Station']+' to '+df['End Station']
    common_freq = df['freq'].mode()[0]
    print("({}) most frequent combination".format(common_freq))

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)



def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # display total travel time
    total_trip = df["Trip Duration"].sum()
    print("the Summation of Travel Time = {}".format(total_trip)) 

    # display mean travel time
    mean_trip = df["Trip Duration"].mean()
    print("Calc. of mean of Travel Time = {}".format(mean_trip))

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('='*50)


def user_stats(df,city): #we 'll set city to the fuction to call it
    """Displays statistics on bikeshare users."""
    """ we used city in the user stats function 
    to :: counts of each gender (only available for NYC and Chicago)
       :: earliest, most recent, most common year of birth (only available for NYC and Chicago)
    """

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types
    count_types = df['User Type'].value_counts()
    print("The Count of user types = \n{}".format(count_types))

    # Display counts of gender
    ''' Note that washington don't have data about Gender
        So we 'll make a Condation here by using "city" 
    '''
    if city != 'washington' :
        user_gend = df['Gender'].value_counts()
        print("There {} in Gender".format(user_gend))

    # Display earliest, most recent, and most common year of birth
        ''' USING (MODE) TO GET EARLIEST BIRTH'''
        early_birth = int(df['Birth Year'].mode()[0]) #Should be integer 
        print("The earliest year of birth = {}".format(early_birth))
        ''' USING (MAX) TO GET RECENT BIRTH'''
        recent_birth = int(df['Birth Year'].max()) #Should be integer
        print("The recent year of birth = {}".format(recent_birth))
        ''' USING (MIN) TO GET COMMON BIRTH'''
        common_birth = int(df['Birth Year'].min()) #Should be integer
        print("The earliest year of birth = {}".format(common_birth))

    else :
        print("Washington don't have Gender data ...")

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)

def to_show_more(df) :
    '''This func more 5 rows from data'''
    print("\nYou can get more data..\n")
    more_data = 0
    ask = input("Do you 5 more rows to see ? -> choose (Yes or NO)\n").lower()
    
    if ask == "yes" :
        while more_data+5 < df.shape[0]:
            print(df.iloc[more_data:more_data+5])
            more_data += 5
            ask = input("Do you 5 more rows to see ? -> choose (Yes or NO)\n").lower()
            if ask == "no" :
                print("Thank for your choice")
                break
    elif ask == "no" :
        print("Thank for your choice")
    
    else :
        print("Check your choice to be correct ...")
        


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        # Adding (city) arg here to func
        user_stats(df,city)
        to_show_more(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            print("\nThanks *-*\n")
            break


if __name__ == "__main__":
	main()
