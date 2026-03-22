CREATE EXTENSION IF NOT EXISTS "pgcrypto";

INSERT INTO schools (id, name, cct) VALUES
('c5b44249-7de9-47b1-9ea6-c865d17947b9', 'Escuela Primaria Benito Juarez', 'CCT1001A'),
('0f2a0a64-0b1c-49f7-a50f-a05917a0472d', 'Escuela Secundaria Tecnica 12', 'CCT1002B'),
('311406f7-80ba-43c1-981f-013ac1da2c59', 'Colegio Miguel Hidalgo', 'CCT1003C'),
('1a20caa6-6e83-4f07-9ef9-42ca7b61afc6', 'Escuela Primaria Lazaro Cardenas', 'CCT1004D'),
(gen_random_uuid(), 'Escuela Telesecundaria 45', 'CCT1005E'),
(gen_random_uuid(), 'Instituto Jose Maria Morelos', 'CCT1006F'),
(gen_random_uuid(), 'Escuela Primaria Emiliano Zapata', 'CCT1007G'),
(gen_random_uuid(), 'Escuela Secundaria General 8', 'CCT1008H'),
(gen_random_uuid(), 'Colegio Sor Juana Ines de la Cruz', 'CCT1009J'),
(gen_random_uuid(), 'Escuela Primaria Vicente Guerrero', 'CCT1010K'),
(gen_random_uuid(), 'Escuela Secundaria Tecnica 21', 'CCT1011L'),
(gen_random_uuid(), 'Instituto Frida Kahlo', 'CCT1012M'),
(gen_random_uuid(), 'Escuela Primaria Octavio Paz', 'CCT1013N'),
(gen_random_uuid(), 'Escuela Telesecundaria 102', 'CCT1014P'),
(gen_random_uuid(), 'Colegio Cuauhtemoc', 'CCT1015Q'),
(gen_random_uuid(), 'Escuela Primaria Jose Vasconcelos', 'CCT1016R'),
(gen_random_uuid(), 'Escuela Secundaria General 5', 'CCT1017S'),
(gen_random_uuid(), 'Instituto Diego Rivera', 'CCT1018T'),
(gen_random_uuid(), 'Escuela Primaria Amado Nervo', 'CCT1019U'),
(gen_random_uuid(), 'Escuela Secundaria Tecnica 33', 'CCT1020V');