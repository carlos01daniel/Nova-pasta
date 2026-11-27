LOCK TABLES `aluno` WRITE;

INSERT INTO `aluno` VALUES (1,'Carlos',1),(2,'Robert',2);

UNLOCK TABLES;

LOCK TABLES `matricula` WRITE;

UNLOCK TABLES;

LOCK TABLES `responsavel` WRITE;

INSERT INTO `responsavel` VALUES (1,'Zéca','111.111.111-11'),(2,'Mbappe','222.222.222-22');

UNLOCK TABLES;

LOCK TABLES `usuario` WRITE;

INSERT INTO `usuario` VALUES (1,'Godofredo','123'),(2,'Felizberta','321'),(3,'Tristão','111');

UNLOCK TABLES;
