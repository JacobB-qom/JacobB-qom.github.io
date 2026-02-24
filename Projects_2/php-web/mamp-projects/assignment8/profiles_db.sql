drop database if exists profile_db;
create database profile_db;
create table profiles(
    id INT unsigned not null auto_increment primary key,
    name varchar(32),
    pic varchar(32),
    about varchar(255)
);

INSERT INTO profiles(name, pic, about) VALUES ('Sally', '✅', 'this is Sally');
INSERT INTO profiles(name, pic, about) VALUES ('Sam', '✨', 'this is Sam');
INSERT INTO profiles(name, pic, about) VALUES ('Jack', '⭐', 'this is Jack');
INSERT INTO profiles(name, pic, about) VALUES ('Jacob', '✅', 'this is Jacob');