function ejemplo_6_11()
  % Ejemplo 6.11 (Alexander y Sadiku, 3.ª ed., sección 6.5, p. 232): inductancia equivalente de una red en escalera.
  % Figura 6.31: 4 H + (7 H || (20 + 12 + 10 H)) + 8 H.
  % Respuesta del libro: Leq = 18 H.
  rama = 20 + 12 + 10;              % H, en serie
  paralelo = 7 * rama / (7 + rama);
  Leq = 4 + paralelo + 8;
  printf('Leq = %.6g H\n', Leq);
end
