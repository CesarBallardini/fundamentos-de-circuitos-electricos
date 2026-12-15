function problema_2_65()
  % Problema 2.65 (Alexander y Sadiku, 3.ª ed., sección 2.8): multiplicador de un voltímetro.
  % Rn = Vfe/Ife - Rm.
  Rn = 50 / 10e-3 - 1e3;   % Rn = Vfe/Ife - Rm
  printf('Rn = %.6g Ω\n', Rn);
end
