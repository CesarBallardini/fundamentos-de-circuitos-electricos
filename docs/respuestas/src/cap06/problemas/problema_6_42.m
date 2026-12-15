function problema_6_42()
  % Problema 6.42 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente de un inductor con pulsos de tensión.
  % Figura 6.67 sobre 5 H con i(0) = -1 A: rampas de 2 A/s durante los pulsos de 10 V.
  L = 5;                              % H
  t = [0 1 2 3 4 5];                  % s
  v = [10 0 10 0 10];                 % V en cada tramo
  i = -1 + [0 cumsum(v / L .* diff(t))];   % A en cada quiebre
  partes = cell(1, numel(t));
  for k = 1:numel(t)
    partes{k} = sprintf('i(%s s) = %s A', numero(t(k)), numero(i(k)));
  end
  texto = sprintf('rampas de %g A/s durante los pulsos y constante entre ellos: %s; %s A después', ...
                  10 / L, strjoin(partes, '; '), numero(i(end)));
  printf('i(t) = %s\n', texto);
end

function s = numero(x)
  % Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico.
  s = strrep(sprintf('%.4g', x), '-', '−');
end
