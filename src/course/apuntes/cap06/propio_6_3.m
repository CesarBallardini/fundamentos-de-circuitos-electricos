function propio_6_3()
  % Ejemplo propio 6.3 (apuntes del capítulo 6, sección 6.3): desbalance en un banco de capacitores de 33 kV.
  % Grupos A y B en serie, 4 unidades de 5 µF cada uno; reparto inverso a la capacitancia con 0, 1 y 2 unidades fuera.
  % Resultado de los apuntes: 9.53 kV y 10 µF; 10.89 y 8.17 kV, 14.3 %, 8.57 µF; 12.70 kV, 33 %, 6.67 µF; 1.043.
  V = 33e3 / sqrt(3);         % V eficaces de fase
  CB = 20e-6;                 % F, grupo B completo
  casos = {'normal', 'una fuera', 'dos fuera'};
  for k = 1:3
    CA = (5 - k) * 5e-6;      % 4, 3 y 2 unidades
    vA = V * CB / (CA + CB);
    printf('%s: vA = %.6g kV\n', casos{k}, vA / 1e3);
    printf('%s: vB = %.6g kV\n', casos{k}, (V - vA) / 1e3);
    printf('%s: sobretensión = %.6g %%\n', casos{k}, (vA / (V / 2) - 1) * 100);
    printf('%s: C fase = %.6g µF\n', casos{k}, CA * CB / (CA + CB) * 1e6);
  end
  printf('12 por grupo: factor = %.6g\n', 2 * 12 / 23);   % 11 unidades frente a 12
end
