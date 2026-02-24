create database accounts_db;

create table accounts (
id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
username VARCHAR(32),
password VARCHAR(32)
);

create table plan(
    plan_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    plan_username VARCHAR(32),
    origin VARCHAR(32),
    destination VARCHAR(32),
    departure_date VARCHAR(16),
    return_date VARCHAR(16),
    highlights VARCHAR (144),
    posted_date VARCHAR(16), 
    cost INT
);

create table review (
    rev_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(32),
    review VARCHAR(144),
    state VARCHAR(24),
    date_reviewed VARCHAR(16),
)