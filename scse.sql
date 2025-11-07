CREATE DATABASE  IF NOT EXISTS `scse` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `scse`;
-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: scse
-- ------------------------------------------------------
-- Server version	8.0.43

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `codefile`
--

DROP TABLE IF EXISTS `codefile`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `codefile` (
  `FileId` varchar(20) NOT NULL,
  `FilePath` varchar(40) DEFAULT NULL,
  `Language` varchar(10) DEFAULT NULL,
  `LastModComHash` datetime DEFAULT NULL,
  `PrId` int DEFAULT NULL,
  PRIMARY KEY (`FileId`),
  KEY `codefile_project_fk` (`PrId`),
  CONSTRAINT `codefile_project_fk` FOREIGN KEY (`PrId`) REFERENCES `project` (`ProjectId`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `codefile`
--

LOCK TABLES `codefile` WRITE;
/*!40000 ALTER TABLE `codefile` DISABLE KEYS */;
INSERT INTO `codefile` VALUES ('F001','auth/login.py','Python','2025-10-24 10:00:00',1),('F002','database/db_connect.py','Python','2025-10-23 14:30:00',1),('F003','frontend/app.js','JavaScript','2025-10-22 18:15:00',1),('F004','ml/train_model.py','Python','2025-10-20 11:45:00',2),('F005','ml/data_loader.py','Python','2025-10-19 09:25:00',2);
/*!40000 ALTER TABLE `codefile` ENABLE KEYS */;
UNLOCK TABLES;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `trg_project_file_insert` AFTER INSERT ON `codefile` FOR EACH ROW BEGIN

    UPDATE project

    SET LastCodeActivityAt = NOW()

    WHERE ProjectId = NEW.PrId;

END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `trg_codefile_update_ts` BEFORE UPDATE ON `codefile` FOR EACH ROW BEGIN
    IF OLD.FilePath <> NEW.FilePath OR
       OLD.Language <> NEW.Language
    THEN
        SET NEW.LastModComHash = NOW();
    END IF;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `trg_project_file_update` AFTER UPDATE ON `codefile` FOR EACH ROW BEGIN
    IF NEW.LastModComHash <> OLD.LastModComHash OR NEW.LastModComHash IS NULL THEN
        UPDATE project
        SET LastCodeActivityAt = NOW()
        WHERE ProjectId = NEW.PrId;
    END IF;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `codesnippet`
--

DROP TABLE IF EXISTS `codesnippet`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `codesnippet` (
  `SnippetID` int NOT NULL,
  `SnippetName` varchar(20) DEFAULT NULL,
  `SnippetType` varchar(10) DEFAULT NULL,
  `StartLine` int DEFAULT NULL,
  `Endline` int DEFAULT NULL,
  `VectorID` varchar(10) DEFAULT NULL,
  `FID` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`SnippetID`),
  KEY `codesnippet_codefile_fk` (`FID`),
  CONSTRAINT `codesnippet_codefile_fk` FOREIGN KEY (`FID`) REFERENCES `codefile` (`FileId`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `codesnippet`
--

LOCK TABLES `codesnippet` WRITE;
/*!40000 ALTER TABLE `codesnippet` DISABLE KEYS */;
INSERT INTO `codesnippet` VALUES (101,'AuthCheck','Function',15,30,'VEC_001','F001'),(102,'DBConnString','Variable',5,5,'VEC_002','F002'),(103,'ClickHandler','Handler',100,115,'VEC_003','F003'),(104,'ModelInit','Block',50,65,'VEC_004','F004'),(105,'DataLoop','Loop',20,40,'VEC_005','F005');
/*!40000 ALTER TABLE `codesnippet` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `feedback`
--

DROP TABLE IF EXISTS `feedback`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `feedback` (
  `FeedbackID` int NOT NULL AUTO_INCREMENT,
  `SearchQuery` varchar(50) DEFAULT NULL,
  `IsHelpfull` char(1) DEFAULT NULL,
  `Comment` varchar(40) DEFAULT NULL,
  `CreatedAt` datetime DEFAULT NULL,
  `UID` varchar(10) DEFAULT NULL,
  `SID` int DEFAULT NULL,
  PRIMARY KEY (`FeedbackID`),
  KEY `feedback_codesnippet_fk` (`SID`),
  KEY `feedback_user_fk` (`UID`),
  CONSTRAINT `feedback_codesnippet_fk` FOREIGN KEY (`SID`) REFERENCES `codesnippet` (`SnippetID`),
  CONSTRAINT `feedback_user_fk` FOREIGN KEY (`UID`) REFERENCES `user` (`UserID`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `feedback`
--

LOCK TABLES `feedback` WRITE;
/*!40000 ALTER TABLE `feedback` DISABLE KEYS */;
INSERT INTO `feedback` VALUES (11,'python login code','Y','Perfect example, solved my issue.','2025-10-24 09:04:19','user_123',101),(12,'connect to db string','N','Connection string is deprecated.','2025-10-24 09:04:19','user_456',102),(13,'javascript event','Y','Needs more comments on error handling.','2025-10-24 09:04:19','user_123',103),(14,'ml model init','Y','Very clear initialization block.','2025-10-24 09:04:19','user_789',104),(15,'python data loading loop','N','Loop is too slow, inefficient.','2025-10-24 09:04:19','user_456',105);
/*!40000 ALTER TABLE `feedback` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `project`
--

DROP TABLE IF EXISTS `project`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `project` (
  `ProjectId` int NOT NULL,
  `projectname` varchar(30) DEFAULT NULL,
  `RepositoryURL` varchar(40) DEFAULT NULL,
  `LastIndexedAt` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `LastCodeActivityAt` datetime DEFAULT NULL,
  PRIMARY KEY (`ProjectId`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `project`
--

LOCK TABLES `project` WRITE;
/*!40000 ALTER TABLE `project` DISABLE KEYS */;
INSERT INTO `project` VALUES (1,'Semantic Code','https://github.com/example/scse','2025-10-24 03:19:17','2025-10-24 08:53:41'),(2,'Explainer','https://github.com/example/scse/ML','2025-10-24 03:19:17','2025-10-24 08:53:41');
/*!40000 ALTER TABLE `project` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `projectcontributer`
--

DROP TABLE IF EXISTS `projectcontributer`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `projectcontributer` (
  `Role` varchar(10) DEFAULT NULL,
  `UID` varchar(10) NOT NULL,
  `PrID` int NOT NULL,
  PRIMARY KEY (`UID`,`PrID`),
  KEY `prcont_project_fk` (`PrID`),
  CONSTRAINT `prcont_project_fk` FOREIGN KEY (`PrID`) REFERENCES `project` (`ProjectId`),
  CONSTRAINT `prcont_user_fk` FOREIGN KEY (`UID`) REFERENCES `user` (`UserID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `projectcontributer`
--

LOCK TABLES `projectcontributer` WRITE;
/*!40000 ALTER TABLE `projectcontributer` DISABLE KEYS */;
/*!40000 ALTER TABLE `projectcontributer` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `snippetdependancy`
--

DROP TABLE IF EXISTS `snippetdependancy`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `snippetdependancy` (
  `CallingSnippetID` int NOT NULL,
  `CalledSnippetID` int NOT NULL,
  PRIMARY KEY (`CallingSnippetID`,`CalledSnippetID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `snippetdependancy`
--

LOCK TABLES `snippetdependancy` WRITE;
/*!40000 ALTER TABLE `snippetdependancy` DISABLE KEYS */;
INSERT INTO `snippetdependancy` VALUES (101,102),(103,101),(104,102),(104,105),(105,102);
/*!40000 ALTER TABLE `snippetdependancy` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `UserID` varchar(10) NOT NULL,
  `Username` varchar(20) DEFAULT NULL,
  `Email` varchar(30) DEFAULT NULL,
  `PasswordHash` varchar(20) DEFAULT NULL,
  `CreatedAt` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`UserID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES ('1','rick','rick@example.com','hash_rick','2025-10-24 03:13:06'),('2','alex','alex@example.com','hash_alex','2025-10-24 03:13:06'),('3','sam','sam@example.com','hash_sam','2025-10-24 03:13:06'),('4','jordan','jordan@example.com','hash_jordan','2025-10-24 03:13:06'),('5','taylor','taylor@example.com','hash_taylor','2025-10-24 03:13:06'),('user_123','JohnDoe','john@example.com','hash123','2025-10-24 03:33:28'),('user_456','JaneSmith','jane@example.com','hash456','2025-10-24 03:33:28'),('user_789','BobBrown','bob@example.com','hash789','2025-10-24 03:33:28');
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping events for database 'scse'
--

--
-- Dumping routines for database 'scse'
--
/*!50003 DROP FUNCTION IF EXISTS `GetContributorRole` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` FUNCTION `GetContributorRole`(
    user_id_in VARCHAR(10),
    project_id_in INT
) RETURNS varchar(10) CHARSET utf8mb4
    READS SQL DATA
BEGIN
    DECLARE user_role VARCHAR(10);

    
    SELECT Role
    INTO user_role
    FROM projectcontributer
    WHERE UID = user_id_in AND PrID = project_id_in
    LIMIT 1;

    
    RETURN user_role;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `AddProjectContributor` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` PROCEDURE `AddProjectContributor`(
    IN contributor_uid VARCHAR(10),
    IN project_id INT,
    IN contributor_role VARCHAR(10)
)
BEGIN
    
    IF EXISTS (
        SELECT 1 
        FROM projectcontributer 
        WHERE UID = contributor_uid AND PrID = project_id
    ) THEN
        
        UPDATE projectcontributer
        SET Role = contributor_role
        WHERE UID = contributor_uid AND PrID = project_id;
    ELSE
        
        INSERT INTO projectcontributer (Role, UID, PrID)
        VALUES (contributor_role, contributor_uid, project_id);
    END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-24  9:32:25
