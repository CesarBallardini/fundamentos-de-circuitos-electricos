function problema_6_38()
  % Problema 6.38 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión de un inductor por tramos.
  % i = t exp(-2t) A en 40 mH para t > 0: v = L di/dt = 40(1 - 2t) exp(-2t) mV; 0 antes.
  L = 40e-3;      % H
  a = L * 1e3;    % mV, coeficiente de (1 - 2t) exp(-2t)
  printf('v(t) = %s mV\n', sprintf('0 para t < 0; $%g(1-2t)e^{-2t}$ para t > 0', a));
end
