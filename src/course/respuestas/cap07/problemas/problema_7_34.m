function problema_7_34()
  % Problema 7.34 (Alexander y Sadiku, 3.ª ed., sección 7.4): derivadas de productos de funciones singulares.
  peso = sin(12);   % sen 4t en t = 3
  printf('a) = %s\n', '$\delta(t-1)$');
  printf('b) = %s\n', '$u(t-6)$');
  printf('c) = %s\n', sprintf('$4\\cos(4t)\\,u(t-3) %.4g\\,\\delta(t-3)$', peso));
end
