CREATE SEQUENCE gov_id_seq START WITH 1000 INCREMENT BY 3;
CREATE TABLE gov_employee (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    gov_id INTEGER DEFAULT nextval('gov_id_seq'),
    name TEXT
);








-- Do not modify below this line --
INSERT INTO gov_employee (name) 
  VALUES
      ('John Doe'),
      ('Jane Doe'),
      ('Jim Beam');

SELECT * FROM gov_employee;
