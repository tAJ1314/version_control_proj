import time
import pandas as pd
import numpy as np

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    months=['All','January', 'February', 'March', 'April', 'May', 'June']
    days=['All','Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    print('Hello! Let\'s explore some US bikeshare data!')
    while True:
        # get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs
        city=input('Please enter the name one of the 3 cities (Chicago, New York City, Washington): ').lower()
        if city not in CITY_DATA:
            print('There is no city ', city,', please Try Again.')
            continue
        else:
            break
    while True:
        # get user input for month (all, january, february, ... , june)
        month= input('Please enter the month you want filter on from January-June, if you want to show them all enter all: ').title()
        if month not in months:
            print('There is no month ', month,', please Try Again.')
            continue
        else:
            break
    while True:
        # get user input for day of week (all, monday, tuesday, ... sunday)
        day=input('Please enter the name of the day, if you want to show them all enter all: ').title()
        if day not in days:
            print('There is no day ', day,', please Try Again.')
            continue
        else:
            break
    print('-'*40)
    return city, month, day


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
    df=pd.read_csv(CITY_DATA[city])
    df['Start Time']= pd.to_datetime(df['Start Time'])
    df['month']= df['Start Time'].dt.month_name()
    df['day']= df['Start Time'].dt.day_name()
    if day.lower() != 'all':
        df=df[df['day']==day]
    if month.lower() != 'all':
        df=df[df['month']==month]

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

     # display the most common month
    print('The most common month is: ',df.month.mode()[0])

    # display the most common day of week
    print('The most common day of week is: ', df.day.mode()[0])

    # display the most common start hour
    print('The most common hour is: ',df['Start Time'].dt.hour.mode()[0])

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

     # display most commonly used start station
    print('The most common start station is: ',df['Start Station'].mode()[0])


    # display most commonly used end station
    print('The most common end station is: ',df['End Station'].mode()[0])

    # display most frequent combination of start station and end station trip
    df['full_route']=df['Start Station'] + "->"+df['End Station']
    print('The most frequent route is: ',df['full_route'].mode()[0])


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # display total travel time
    print('Total travel time: ',df['Trip Duration'].sum())

    # display mean travel time
    print('Mean travel time: ',df['Trip Duration'].mean())

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types
    print('The user types and there counts: \n\t',df['User Type'].value_counts())
    # Display counts of gender
    if 'Gender' in df.columns:
        print('The user gender and there counts: \n\t',df['Gender'].value_counts())
    # Display earliest, most recent, and most common year of birth
    if 'Birth Year' in df.columns:

        print('The earliest year of birth is: ',int(df['Birth Year'].min()))
        print('The most recent year of birth is: ',int(df['Birth Year'].max()))
        print('The most common year of birth is: ',int(df['Birth Year'].mode()[0]))


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
