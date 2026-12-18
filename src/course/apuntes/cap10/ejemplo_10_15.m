function ejemplo_10_15()
  % Ejemplo 10.15 (Alexander y Sadiku, 3.ª ed., sección 10.9, p. 438): multiplicador de capacitancia.
  % Ceq = (1 + R2/R1) C, en nF.
  % Respuesta del libro: Ceq = 101 nF.
  R1 = 10e3; R2 = 1e6; C = 1e-9;
  Ceq_nF = (1 + R2/R1) * C * 1e9;
  printf('Ceq = %.6g nF\n', Ceq_nF);
end
