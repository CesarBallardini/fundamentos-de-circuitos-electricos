function propio_1_3()
  % Ejemplo propio 1.3 (apuntes del capítulo 1, sección 1.5): un resistor en la red de 50 Hz.
  % p = v i con v = 300 cos(100πt) V e i = 4 cos(100πt) A; energía de un período con integral; P media = wT/T.
  % Resultado de los apuntes: wT = 12 J, P media = 600 W, p máxima = 1200 W, 1.8 kWh en 3 h.
  periodo = 1 / 50;                                                  % s
  potencia = @(t) 300 * cos(100*pi*t) .* 4 .* cos(100*pi*t);         % W
  wT = integral(potencia, 0, periodo);
  Pmedia = wT / periodo;
  printf('wT = %.6g J\n', wT);
  printf('P media = %.6g W\n', Pmedia);
  printf('p max = %.6g W\n', potencia(0));
  printf('w en 3 h = %.6g kWh\n', Pmedia * 3 / 1000);
end
