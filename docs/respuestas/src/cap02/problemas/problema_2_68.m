function problema_2_68()
  % Problema 2.68 (Alexander y Sadiku, 3.ª ed., sección 2.8): el error de un amperímetro.
  % Reducción serie-paralelo con y sin el 1 Ω del amperímetro (figura 2.128).
  Rp = 1 / (1/40 + 1/60);
  i = 4 / (16 + Rp);
  i_med = 4 / (16 + 1 + Rp);
  printf('a) I = %.6g A\n', i);
  printf('b) I'' = %.6g A\n', i_med);
  printf('c) error = %.6g %%\n', abs(i - i_med) / i * 100);
end
