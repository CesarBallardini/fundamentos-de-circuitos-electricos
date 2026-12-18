function ejemplo_13_5()
  % Ejemplo 13.5 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 571): el T equivalente de un transformador lineal.
  % La = L1 - M, Lb = L2 - M, Lc = M (13.45).
  % Respuesta del libro: La = 8 H, Lb = 2 H, Lc = 2 H.
  L1 = 10; L2 = 4; M = 2;
  printf('La = %.6g H\n', L1 - M);
  printf('Lb = %.6g H\n', L2 - M);
  printf('Lc = %.6g H\n', M);
end
