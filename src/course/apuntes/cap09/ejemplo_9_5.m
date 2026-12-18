function ejemplo_9_5()
  % Ejemplo 9.5 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 383): senoides de dos fasores.
  % a) I = -3 + j4 A = 5∠126.87° A; b) V = j8 e^(-j20°) V = 8∠70° V.
  % Respuesta del libro: a) i = 5 cos(ωt + 126.87°) A; b) v = 8 cos(ωt + 70°) V.
  I = -3 + 4j;
  V = 8j * exp(-1j * 20 * pi / 180);
  printf('a) Im = %.6g A\n', abs(I));
  printf('a) φ = %.6g °\n', angle(I) * 180 / pi);
  printf('b) Vm = %.6g V\n', abs(V));
  printf('b) φ = %.6g °\n', angle(V) * 180 / pi);
end
