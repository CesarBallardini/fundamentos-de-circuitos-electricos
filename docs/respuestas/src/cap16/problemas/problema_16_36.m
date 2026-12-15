function problema_16_36()
  % Problema 16.36 (Alexander y Sadiku, 3.ª ed., sección 16.4): respuesta al impulso en fracciones simples.
  polos = [-1 -2 -4];               % H(s) = 5/(s + 1) - 3/(s + 2) + 6/(s + 4)
  residuos = [5 -3 6];
  h = @(t) sum(residuos .* exp(polos * t));
  printf('h(t) = %s\n', '$5e^{-t} - 3e^{-2t} + 6e^{-4t}$');
  printf('h(0.5 s) = %.6g\n', h(0.5));
  printf('h(1 s) = %.6g\n', h(1));
end
