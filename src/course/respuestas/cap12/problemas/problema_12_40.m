function problema_12_40()
  % Problema 12.40 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia de una delta de 21 + j24 Ω.
  % Por fase: Ia = 100/(Zl + ZΔ/3); P = 3 |Ia|^2 Re(ZΔ/3).
  z_y = (21 + 24j) / 3;
  ia = 100 / ((1 + 0.5j) + z_y);
  printf('P = %.6g W\n', 3 * abs(ia)^2 * real(z_y));
end
