-- Comptage global
SELECT 'raw_dvf' AS table_name, COUNT(*) FROM raw_dvf;
SELECT 'raw_insee' AS table_name, COUNT(*) FROM raw_insee;

-- Top communes par volume DVF
SELECT code_commune, COUNT(*) AS n
FROM raw_dvf
GROUP BY code_commune
ORDER BY n DESC
LIMIT 10;

-- Périodes INSEE disponibles par indicateur/zone
SELECT indicateur, zone, MIN(annee) AS an_min, MAX(annee) AS an_max
FROM raw_insee
GROUP BY indicateur, zone;
