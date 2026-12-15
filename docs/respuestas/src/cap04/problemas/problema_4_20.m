function problema_4_20()
  % Problema 4.20 (Alexander y Sadiku, 3.ª ed., sección 4.4): reducción a una sola fuente de tensión.
  % Fuentes de tensión en serie a fuentes de corriente en paralelo; se suman; de nuevo a tensión.
  i_total = 3 + 12 / 20 + 16 / 40;        % fuentes de corriente en paralelo
  r = 1 / (1 / 10 + 1 / 20 + 1 / 40);    % 10 || 20 || 40
  printf('Vs = %.6g V\n', i_total * r);
  printf('R = %.6g Ω\n', r);
end
