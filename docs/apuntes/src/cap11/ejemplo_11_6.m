function ejemplo_11_6()
  % Ejemplo 11.6 (Alexander y Sadiku, 3.ª ed., sección 11.3, p. 467): la carga resistiva que extrae la máxima potencia.
  % ZTh = (40 − j30) || j20; VTh por divisor; RL = |ZTh|; P = ½|VTh/(ZTh + RL)|² RL.
  % Respuesta del libro: RL = 24.25 Ω, P = 39.29 W (calculada con |I| = 1.8 A).
  Vs = 150 * exp(1i * deg2rad(30));   % V, pico
  Z1 = 40 - 30i; ZL = 20i;            % Ω
  ZTh = Z1 * ZL / (Z1 + ZL);
  VTh = Vs * ZL / (Z1 + ZL);          % divisor de tensión
  RL = abs(ZTh);
  I = VTh / (ZTh + RL);
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('RL = %.6g Ω\n', RL);
  printf('P = %.6g W\n', 0.5 * abs(I)^2 * RL);
end
