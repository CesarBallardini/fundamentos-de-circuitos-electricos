function problema_de_practica_6_4()
  % Problema de práctica 6.4 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 221): tensión con una corriente en rampa.
  % Figura 6.11 en 1 mF: el área bajo i(t), dividida por C.
  % Respuesta del libro: 100 mV en 2 ms y 400 mV en 5 ms.
  C = 1e-3;                     % F
  Imax = 0.1; t1 = 2e-3;        % A y s: la rampa llega a 100 mA en 2 ms
  q2 = 0.5 * Imax * t1;         % C, área del triángulo
  q5 = q2 + Imax * (5e-3 - t1); % C, más el rectángulo de 2 a 5 ms
  printf('v(2 ms) = %.6g mV\n', q2 / C * 1e3);
  printf('v(5 ms) = %.6g mV\n', q5 / C * 1e3);
end
