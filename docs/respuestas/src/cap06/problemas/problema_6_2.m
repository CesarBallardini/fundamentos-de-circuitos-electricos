function problema_6_2()
  % Problema 6.2 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión y corriente a partir de la energía.
  % w = 10 cos^2(377t) J en 20 µF: v = sqrt(2w/C) = 1000 cos 377t V e i = C dv/dt.
  C = 20e-6;               % F
  Vm = sqrt(2 * 10 / C);   % V, amplitud de v
  Im = C * 377 * Vm;       % A, amplitud de i
  printf('v(t) = %s V\n', sprintf('$%g\\cos 377t$', Vm));
  printf('i(t) = %s A\n', sprintf('$-%g\\sin 377t$', Im));
end
