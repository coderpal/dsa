-- Write your PostgreSQL query statement 
select email as Email
from Person
group by email
having count(*) > 1
