function problema_14_70()
  % Problema 14.70 (Alexander y Sadiku, 3.ª ed., sección 14.8): pasabajas Sallen-Key de ganancia unitaria.
  % Nodal en a y b con el seguidor: H = 1/(s²R1R2C1C2 + s(R1 + R2)C2 + 1); H(0) = 1 y H(∞) = 0.

  printf('a) H(s) = %s\n', '$\frac{1}{s^{2}R_1R_2C_1C_2 + s(R_1 + R_2)C_2 + 1}$');
  printf('b) H(0) y H(∞) = %s\n', lista([1 / 1, 0]));
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
