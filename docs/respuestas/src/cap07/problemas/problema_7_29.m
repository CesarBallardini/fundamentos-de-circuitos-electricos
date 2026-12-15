function problema_7_29()
  % Problema 7.29 (Alexander y Sadiku, 3.ª ed., sección 7.4): exponenciales encendidas por escalones y un impulso.
  x1 = 10 * exp(-1);   % salto de x en t = 1
  y0 = 10 * exp(1);    % salto de y en t = 0
  peso = cos(4);       % peso del impulso de z en t = 1
  printf('a) x(t) = %s\n', sprintf('0 para t < 1; en t = 1 salta a $10e^{-1}$ = %.4g y decae como $10e^{-t}$', x1));
  printf('b) y(t) = %s\n', sprintf('0 para t < 0; en t = 0 salta a $10e$ = %.4g y decae como $10e^{-(t-1)}$', y0));
  printf('c) z(t) = %s\n', sprintf('$\\cos(4)\\,\\delta(t-1) = %.4g\\,\\delta(t-1)$: un impulso negativo en t = 1', peso));
end
