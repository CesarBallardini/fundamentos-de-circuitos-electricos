function ejemplo_11_16()
  % Ejemplo 11.16 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 484): la lectura de un wattímetro.
  % VL = Vs ZL/(Zserie + ZL); SL = |VL|²/ZL*; el wattímetro indica Re(VL I*).
  % Respuesta del libro: P = 432.7 W (S de la carga, 432.7 − j324.5 VA; el libro imprime 423.7 − j324.6 VA, errata).
  Vs = 150;                             % V rms
  Z_serie = 12 + 10i; Z_carga = 8 - 6i; % Ω
  VL = Vs * Z_carga / (Z_serie + Z_carga);   % divisor de tensión
  I = Vs / (Z_serie + Z_carga);              % corriente de la bobina de corriente
  S_carga = abs(VL)^2 / conj(Z_carga);
  printf('S carga = %.6g%+.6gj VA\n', real(S_carga), imag(S_carga));
  printf('P wattímetro = %.6g W\n', real(VL * conj(I)));
end
