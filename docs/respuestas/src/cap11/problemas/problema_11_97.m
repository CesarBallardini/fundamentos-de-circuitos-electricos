function problema_11_97()
  % Problema 11.97 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): carga con dos conductores.
  % I = 240/(2Zconductor + Zcarga); P = |I|²·100.
  Z_conductor = 0.1 + 1i; Z_carga = 100 + 20i;   % Ω
  I = 240 / (2 * Z_conductor + Z_carga);
  printf('P carga = %.6g W\n', abs(I)^2 * real(Z_carga));
end
