function problema_1_35()
  % Problema 1.35 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía de una planta en media hora.
  % Figura 1.33: W = Σ P Δt con escalones de 5 min.
  potencias = [5, 4, 3, 8, 4, 4];   % MW, un valor por cada 5 min
  printf('W = %.6g MWh\n', sum(potencias) * 5 / 60);
end
