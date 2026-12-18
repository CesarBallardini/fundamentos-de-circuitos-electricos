function problema_7_84()
  % Problema 7.84 (Alexander y Sadiku, 3.ª ed., sección 7.9): tiempo para que la corriente de una bobina llegue al 60 %.
  tau = 160e-3 / 8;
  printf('τ = %.6g ms\n', tau * 1e3);
  printf('t 60 %% = %.6g ms\n', tau * log(1 / (1 - 0.6)) * 1e3);
end
