create database demo;
use demo;
create table Employee(emp_id int primary key ,
Name varchar(255),
Dept varchar(100) ,
Location varchar(255));
insert into Employee values(1,"ram","hr","chennai");
insert into Employee values(2,"raju","worker","chennai");
insert into Employee values(3,"sathya","worker","chennai",2);
insert into Employee values(4,"santhosh","worker","chennai",3);

describe employee;
select * from employee;

create table Branch(branch_id int primary key ,
address varchar(255)); 
alter table employee  add  branch_id int; 
alter table employee add
Constraint fk_branch foreign key(branch_id) references branch(branch_id);
describe employee;
insert into branch values(2,"bangalore"),(3,"pune");
describe branch;
select * from branch;
select * from  employee;
update employee set branch_id = 1 where emp_id=1;
update employee set branch_id = 3 where emp_id=2;
select e.name,e.dept,b.address from employee as e join branch as b
on e.branch_id = b.branch_id;
select e.name,e.dept,b.address from employee as e left join branch as b
on e.branch_id = b.branch_id;