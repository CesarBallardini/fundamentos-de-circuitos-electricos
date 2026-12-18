function ejemplo_12_7()
  % Ejemplo 12.7 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 523): factor de potencia de un motor trifásico.
  % S = sqrt(3) VL IL; fp = P/S.
  % Respuesta del libro: S = 6935.13 VA, fp = 0.8075.
  s = sqrt(3) * 220 * 18.2;
  printf('S = %.6g VA\n', s);
  printf('fp = %.6g\n', 5600 / s);
end
