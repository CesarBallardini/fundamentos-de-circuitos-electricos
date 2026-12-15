function problema_6_67()
  % Problema 6.67 (Alexander y Sadiku, 3.ª ed., sección 6.6): salida de un integrador con entrada senoidal.
  % vi = 10 sen 50t mV, RC = 2 ms: vo = -(1/RC) int vi = -100(1 - cos 50t) mV.
  RC = 50e3 * 0.04e-6;    % s
  a = 1 / RC * 10 / 50;   % mV
  printf('vo(t) = %s mV\n', sprintf('$-%g(1-\\cos 50t)$', a));
  printf('vo(t) con vo(0) = 100 mV = %s mV\n', sprintf('$%g\\cos 50t$', a));
end
