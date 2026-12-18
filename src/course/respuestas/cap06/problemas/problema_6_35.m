function problema_6_35()
  % Problema 6.35 (Alexander y Sadiku, 3.ª ed., sección 6.4): inductancia a partir de una rampa de corriente.
  % L = v Dt/Di con 160 mV, 2 ms y 50 mA.
  L = 0.160 * 2e-3 / (0.100 - 0.050);   % H
  printf('L = %.6g mH\n', L * 1e3);
end
