USE demodb;

create table users (
    id int auto_increment primary key,
    city varchar(100) not null,
    temprature float not null
)