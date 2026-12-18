function ejemplo_6_1()
  % Ejemplo 6.1 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 220): carga y energía de un capacitor.
  % 3 pF a 20 V: q = Cv y w = Cv^2/2.
  % Respuesta del libro: q = 60 pC y w = 600 pJ.
  C = 3e-12;   % F
  v = 20;      % V
  q = C * v;
  w = 0.5 * C * v^2;
  printf('q = %.6g pC\n', q * 1e12);
  printf('w = %.6g pJ\n', w * 1e12);
end
