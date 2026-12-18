function ejemplo_4_15()
  % Ejemplo 4.15 (Alexander y Sadiku, 3.ª ed., sección 4.9, pp. 154–155): barrido de la carga para la máxima potencia.
  % Barrido de RL de 100 ohm a 5 kohm cada 100 ohm; p = RL (1/(1 kohm + RL))^2.
  % Respuesta del libro: 250 uW con RL = 1 kohm.
  rl = 100:100:5000;                % ohm
  p = rl .* (1 ./ (1e3 + rl)).^2;   % W
  [p_max, k] = max(p);
  printf('RL de máxima potencia = %.6g kΩ\n', rl(k) / 1e3);
  printf('p máx = %.6g µW\n', p_max * 1e6);
  printf('p con 500 Ω = %.6g µW\n', p(rl == 500) * 1e6);
  printf('p con 2 kΩ = %.6g µW\n', p(rl == 2000) * 1e6);
end
