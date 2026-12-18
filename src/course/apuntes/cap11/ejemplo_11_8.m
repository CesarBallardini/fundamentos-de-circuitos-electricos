function ejemplo_11_8()
  % Ejemplo 11.8 (Alexander y Sadiku, 3.ª ed., sección 11.4, p. 470): valor eficaz de una senoide en media onda.
  % Vrms² = (1/2π)∫100 sen²t dt de 0 a π = 25; P = Vrms²/R.
  % Respuesta del libro: Vrms = 5 V, P = 2.5 W.
  T = 2 * pi;                % s
  integral = 100 * pi / 2;   % integral de 0 a pi de (10 sen t)^2
  Vrms = sqrt(integral / T);
  printf('Vrms = %.6g V\n', Vrms);
  printf('P 10 Ω = %.6g W\n', Vrms^2 / 10);
end
