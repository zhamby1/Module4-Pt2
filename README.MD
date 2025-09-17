# Compound Conditions and Elif
Compound conditions and elif statements allow you to have multi-alternative or multi-checked conditions.  In other words, I can check for multiple conditions or multiple evaluations on a variable outside of the traditional if-else statement

# Compound Conditions

Compound conditions allow you to perform more complex evaluations utilizing one if statement.  They can perform most of the same functions as nested if statements, without the complexity

Here are the following compound conditions and what they do

- AND - both conditions must be true for the if-else statement to evaluate to true.  If one or more condition results in a false, then the whole if statement is false. 

- OR - only ONE of the conditions must be true for the if statement to evaluate to true.  The evalaution only evaluates to false if all conditions are false 

- NOT - reverses an evaluation to the opposite truth statement..ie. false becomes true and true becomes false.  This is different from != because we can evaluate multiple conditions and reverse it or evaluate things outside of =

Here are some examples in Python

AND:

```python
if us_citizen == "y" and age >= 18:
    print("You can vote")
```

OR:

```python
if age >= 65 or age <= 12:
    print("You get a discount")
```

NOT

```python
if not(department == 1 or department == 2):
    print("The employee does not belong to department 1 or 2")

```

## Elif Statements

Elifs (or else-if) allow for more than 2 conditions to be compared with a single variable.  You no longer are limited to just an if and an else.  You can use an else if to make multiple conditions apply.  This allows you to make your code more readable as well as allow for better code evaluation.

Elifs are a little more flexible case or switch-case statments.  They allow for a list of conditions versus a list of equal values you must use.

We use the word elif to create an else-if statment

Here is an example

```python
year = 3
if year == 1:
    print("Tution 10 percent discount")
elif year == 2:
    print("Tution 20 percent discount")
elif year == 3:
    print("Tuition 30 percent discount")
else:
    print("Tution 40 percent discount")
```