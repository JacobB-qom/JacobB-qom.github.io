CREATE DATABASE test;
USE test;

CREATE TABLE user(
    id INTEGER UNSIGNED NOT NULL AUTO_INCREMENT,
    username VARCHAR(64) NOT NULL,
    name VARCHAR(64) NOT NULL,
    email VARCHAR(64) NOT NULL,
    PRIMARY KEY(ID)
);


INSERT INTO user (username, name, email)
VALUES ('john', 'John Doe', 'johndoe@site.cxx');

INSERT INTO user (username, name, email)
VALUES ('susan', 'Susan Doe', 'susandoe@site.cxx');

INSERT INTO user (username, name, email)
VALUES ('jack', 'Jack Doe', 'jackdoe@site.cxx');


