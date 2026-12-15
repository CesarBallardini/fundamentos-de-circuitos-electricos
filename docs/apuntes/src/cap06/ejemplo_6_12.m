function ejemplo_6_12()
  % Ejemplo 6.12 (Alexander y Sadiku, 3.ª ed., sección 6.5, p. 233): inductores con corrientes iniciales.
  % Figura 6.33: i = 4(2 - exp(-10t)) mA por 2 H y luego 4 H (i1) || 12 H (i2), con i2(0) = -1 mA.
  % Cada tensión es L di/dt con di/dt = 40 exp(-10t) mA/s; cada corriente de rama, su inicial más (1/L) int v2.
  % Respuesta del libro: i1(0) = 5 mA; v = 200e^(−10t) mV, v1 = 80e^(−10t) mV, v2 = 120e^(−10t) mV; i1 = 8 − 3e^(−10t) mA e i2 = −e^(−10t) mA.
  i0 = 4 * (2 - 1);                % mA, i(0)
  i1_0 = i0 - (-1);                % mA, LCK en t = 0
  Lp = 4 * 12 / (4 + 12);          % H, el paralelo
  di = 4 * 10;                     % mA/s, coeficiente de di/dt
  v = (2 + Lp) * di; v1 = 2 * di; v2 = Lp * di;   % mV, coeficientes de exp(-10t)
  i1_inf = i1_0 + v2 / 10 / 4; i1_coef = v2 / 10 / 4;
  printf('i1(0) = %.6g mA\n', i1_0);
  printf('v(t) = %s mV\n', sprintf('$%ge^{-10t}$', v));
  printf('v1(t) = %s mV\n', sprintf('$%ge^{-10t}$', v1));
  printf('v2(t) = %s mV\n', sprintf('$%ge^{-10t}$', v2));
  printf('i1(t) = %s mA\n', sprintf('$%g-%ge^{-10t}$', i1_inf, i1_coef));
  printf('i2(t) = %s mA\n', '$-e^{-10t}$');
  printf('i1(0.1 s) = %.6g mA\n', i1_inf - i1_coef * exp(-1));
  printf('v(0.1 s) = %.6g mV\n', v * exp(-1));
end
