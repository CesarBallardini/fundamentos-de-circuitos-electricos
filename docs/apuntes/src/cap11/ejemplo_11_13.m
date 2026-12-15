function ejemplo_11_13()
  % Ejemplo 11.13 (Alexander y Sadiku, 3.ª ed., sección 11.7, p. 478): potencia compleja de fuente, línea y carga.
  % I = Vs/(Zlínea + Zcarga); S = |I|²Z de cada tramo; la fuente entrega Vs I*.
  % Respuesta del libro: I = 10.67∠22.83° A rms, S línea = 455.4 + j227.7 VA, S carga = 1708 − j1139 VA, S fuente =
  % 2163.5 − j910.8 VA.
  Vs = 220;                          % V rms
  Z_linea = 4 + 2i; Z_carga = 15 - 10i;   % Ω
  I = Vs / (Z_linea + Z_carga);
  printf('|I| = %.6g A\n', abs(I));
  printf('S línea = %.6g%+.6gj VA\n', real(abs(I)^2 * Z_linea), imag(abs(I)^2 * Z_linea));
  printf('S carga = %.6g%+.6gj VA\n', real(abs(I)^2 * Z_carga), imag(abs(I)^2 * Z_carga));
  printf('S fuente = %.6g%+.6gj VA\n', real(Vs * conj(I)), imag(Vs * conj(I)));
end
