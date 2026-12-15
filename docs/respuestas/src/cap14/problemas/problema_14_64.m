function problema_14_64()
  % Problema 14.64 (Alexander y Sadiku, 3.ª ed., sección 14.8): inversor con dos redes RC.
  % H = −Zf/Zi con Zi = Ri + 1/sCi y Zf = Rf ∥ 1/sCf; H(0) = H(∞) = 0: pasabanda.

  printf('H(s) = %s\n', '$-\frac{sR_fC_i}{(1 + sR_fC_f)(1 + sR_iC_i)}$');
  printf('tipo = %s\n', 'pasabanda');
end
