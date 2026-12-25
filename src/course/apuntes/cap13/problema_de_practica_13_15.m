function problema_de_practica_13_15()
  % Problema de práctica 13.15 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 593): un transformador de medición.
  % N1/N2 = V1/V2 = 13 200/120; n = N2/N1.
  % Respuesta del libro: 110.
  V1 = 13.2e3; V2 = 120;
  relacion = V1 / V2;
  printf('N1/N2 = %.6g\n', relacion);
  printf('n = %.6g\n', 1 / relacion);
  printf('tensión de la línea con la lectura = %.6g kV\n', V2 * relacion / 1000);
end
