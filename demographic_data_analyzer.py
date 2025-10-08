import pandas as pd
from pandas import value_counts
def calculate_demographic_data(print_data=True):
    # read the file
    df= pd.read_csv('adult.data.csv')
    #How many people of each race are represented
    race_count=df['race'].value_counts()
    # the average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)
    #the percentage of people who have a Bachelor's degree
    percentage_bachelors = round(df[df['education'] == 'Bachelors'].shape[0] / df.shape[0] * 100, 1)
    # percentage of people with advance education make more than 50k
    Q1=df['education'].isin(['Bachelors','Masters','Doctorate'])
    Q2=df['salary'] == '>50K'
    higher_education_rich = round((Q1 & Q2).sum() / Q1.sum() * 100, 1)
    # people without advanced education and gain more than 50k
    lower_education_rich = round((~Q1 & Q2).sum() / (~Q1).sum() * 100, 1)
    # minimum hours that a person work per week
    min_work=df['hours-per-week'].min()
    #percentage of the people who work the minimum number of hours per week have a salary of more than 50K
    q1=df['hours-per-week']==min_work
    rich_percentage = round((q1 & Q2).sum() / q1.sum() * 100, 1)
    #What country has the highest percentage of people that earn >50K and what is that percentage
    percentages=(df['native-country'][Q2].value_counts() / df['native-country'].value_counts()*100).sort_values(ascending=False)
    highest_earning_country=percentages.index[0]
    highest_earning_country_percentage = round(percentages.iloc[0], 1)
    #the most popular occupation for those who earn >50K in India
    top_IN_occupation=df[(df['native-country'] == 'India') & Q2]['occupation'].value_counts().index[0]

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
            highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }