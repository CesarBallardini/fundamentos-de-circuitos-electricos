function ejemplo_11_7()
  % Ejemplo 11.7 (Alexander y Sadiku, 3.ª ed., sección 11.4, p. 469): valor eficaz de una onda por tramos.
  % Irms² = (1/4)[∫(5t)² dt de 0 a 2 + ∫100 dt de 2 a 4]; P = Irms² R.
  % Respuesta del libro: Irms = 8.165 A, P = 133.3 W.
  T = 4;                         % s
  integral_rampa = 25 * 2^3 / 3; % integral de 0 a 2 de (5t)^2
  integral_constante = 100 * 2;  % integral de 2 a 4 de (-10)^2
  Irms = sqrt((integral_rampa + integral_constante) / T);
  printf('Irms = %.6g A\n', Irms);
  printf('P 2 Ω = %.6g W\n', Irms^2 * 2);
end
