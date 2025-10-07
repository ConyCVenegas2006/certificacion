-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema mydb
-- -----------------------------------------------------
-- -----------------------------------------------------
-- Schema certificacion_db
-- -----------------------------------------------------
DROP SCHEMA IF EXISTS `certificacion_db` ;

-- -----------------------------------------------------
-- Schema certificacion_db
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `certificacion_db` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci ;
USE `certificacion_db` ;

-- -----------------------------------------------------
-- Table `certificacion_db`.`users`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `certificacion_db`.`users` ;

CREATE TABLE IF NOT EXISTS `certificacion_db`.`users` (
  `id` INT UNSIGNED NOT NULL AUTO_INCREMENT,
  `first_name` VARCHAR(100) NOT NULL,
  `last_name` VARCHAR(100) NOT NULL,
  `email` VARCHAR(255) NOT NULL,
  `password` VARCHAR(255) NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `uq_users_email` (`email` ASC) VISIBLE)
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


-- -----------------------------------------------------
-- Table `certificacion_db`.`asesorias`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `certificacion_db`.`asesorias` ;

CREATE TABLE IF NOT EXISTS `certificacion_db`.`asesorias` (
  `id` INT UNSIGNED NOT NULL AUTO_INCREMENT,
  `title` VARCHAR(200) NOT NULL,
  `date` DATETIME NOT NULL,
  `duration` DECIMAL(4,2) NOT NULL COMMENT 'Horas (ej: 1.5 para 1 hora 30 minutos)',
  `notes` VARCHAR(255) NULL DEFAULT NULL,
  `tutor_id` INT UNSIGNED NULL DEFAULT NULL,
  `requester_id` INT UNSIGNED NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  INDEX `idx_asesorias_date` (`date` ASC) VISIBLE,
  INDEX `idx_asesorias_requester` (`requester_id` ASC) VISIBLE,
  INDEX `idx_asesorias_tutor` (`tutor_id` ASC) VISIBLE,
  CONSTRAINT `fk_asesorias_requester`
    FOREIGN KEY (`requester_id`)
    REFERENCES `certificacion_db`.`users` (`id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT `fk_asesorias_tutor`
    FOREIGN KEY (`tutor_id`)
    REFERENCES `certificacion_db`.`users` (`id`)
    ON DELETE SET NULL
    ON UPDATE CASCADE)
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
