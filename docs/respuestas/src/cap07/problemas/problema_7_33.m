function problema_7_33()
  % Problema 7.33 (Alexander y Sadiku, 3.ª ed., sección 7.4): corriente de un inductor con un impulso de tensión.
  salto = 20e-3 / 10e-3;   % peso del impulso [V·s] dividido por L [H]
  printf('i(t) = %s A\n', sprintf('$%.4gu(t-2)$', salto));
end
