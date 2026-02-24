DROP DATABASE IF EXISTS message_db; 
CREATE DATABASE message_db;
USE message_db;
CREATE TABLE messages (
            id INT unsigned not null auto_increment primary key,
            author varchar(32), 
            message varchar(255),
            posted_on varchar(32)
            );
