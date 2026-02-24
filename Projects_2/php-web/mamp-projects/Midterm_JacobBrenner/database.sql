DROP DATABASE IF EXISTS road_rants;
CREATE DATABASE road_rants;
USE road_rants;
CREATE TABLE plates (
    plate_id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    state VARCHAR(24),
    serial VARCHAR(24)
);
CREATE TABLE messages (
    message_id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    f_plate_id INT UNSIGNED NOT NULL,
    INDEX f_id (f_plate_id),
    FOREIGN KEY (f_plate_id) REFERENCES plates(plate_id),
    name VARCHAR(24),
    subject VARCHAR(24),
    message VARCHAR(244),
    post_date VARCHAR(10)
);