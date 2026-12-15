function problema_4_90()
  % Problema 4.90 (Alexander y Sadiku, 3.ª ed., sección 4.10): puente de Wheatstone con un potenciómetro.
  % Equilibrio del puente: 2k/Rp = 4k/Rx; la escala del potenciómetro de 100 ohm es lineal.
  rp = 42.6 * 2e3 / 4e3;   % equilibrio: 2k/Rp = 4k/Rx
  printf('R del cursor = %.6g Ω\n', rp);
  printf('fracción del recorrido = %.6g\n', rp / 100);
end
