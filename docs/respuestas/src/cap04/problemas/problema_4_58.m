function problema_4_58()
  % Problema 4.58 (Alexander y Sadiku, 3.ª ed., secciones 4.5 y 4.6): resistencia vista por la carga.
  % LCK en m con vs apagada: coeficiente * vm = 0, así que vm = ib = 0 y la corriente de prueba es nula.
  r1 = 1e3; r2 = 2e3; beta = 100;      % valores cualesquiera: el resultado no depende de ellos
  coeficiente = 1 / r2 + (1 + beta) / r1;   % LCK en m: coeficiente * vm = 0
  vm = 0 / coeficiente;                % única solución, porque el coeficiente no es nulo
  ib = -vm / r1;
  i_prueba = beta * ib;                % corriente que entra por el terminal de carga
  if i_prueba == 0
    rth = '$\infty$';
  else
    rth = sprintf('%g', 1 / i_prueba);
  end
  printf('RTh = %s\n', rth);
end
