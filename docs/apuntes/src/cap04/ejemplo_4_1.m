function ejemplo_4_1()
  % Ejemplo 4.1 (Alexander y Sadiku, 3.ª ed., sección 4.2, p. 129): linealidad con una fuente controlada.
  % Mallas [i1; i2] con vx = 2 i1: 12 i1 - 4 i2 = -vs y -10 i1 + 16 i2 = vs; Io = i2.
  % Respuesta del libro: Io = 24/76 A con 24 V; con 12 V imprime 12/16 A (errata de 12/76 A).
  A = [12 -4; -10 16];
  x12 = A \ [-12; 12];
  x24 = A \ [-24; 24];
  printf('Io con 12 V = %.6g A\n', x12(2));
  printf('Io con 24 V = %.6g A\n', x24(2));
end
