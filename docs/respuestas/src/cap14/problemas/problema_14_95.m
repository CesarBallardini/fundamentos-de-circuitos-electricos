function problema_14_95()
  % Problema 14.95 (Alexander y Sadiku, 3.ª ed., sección 14.12): sintonía de una antena con un capacitor variable.
  % ω0 = 1/√(LC) con C = 360 y 40 pF, L = 240 µH; Q = ω0L/R con R = 12 Ω.
  L = 240e-6;
  R = 12;
  extremos = 1 ./ sqrt(L * [360e-12 40e-12]);
  printf('a) f mínima y máxima = %s Hz\n', lista(extremos / (2 * pi)));
  printf('b) Q en cada extremo = %s\n', lista(extremos * L / R));
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
