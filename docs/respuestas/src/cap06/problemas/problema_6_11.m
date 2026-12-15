function problema_6_11()
  % Problema 6.11 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión de un capacitor con corriente escalonada.
  % Figura 6.48 sobre 4 mF con v(0) = 10 V: en cada tramo, rampa de pendiente i/C.
  C = 4e-3;                          % F
  t = [0 2 4 6 8];                   % s
  i = [15e-3 -10e-3 0 10e-3];        % A en cada tramo
  pendientes = i / C;                % V/s
  v = 10 + [0 cumsum(pendientes .* diff(t))];   % V en cada quiebre
  partes = cell(1, numel(t));
  for k = 1:numel(t)
    partes{k} = sprintf('v(%s s) = %s V', numero(t(k)), numero(v(k)));
  end
  texto = ['rectas entre ' strjoin(partes, '; ') '; constante después'];
  lista = strjoin(arrayfun(@(x) sprintf('%.6g', x), pendientes, 'UniformOutput', false), ', ');
  printf('v(t) = %s\n', texto);
  printf('pendientes = %s V/s\n', lista);
end

function s = numero(x)
  % Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico.
  s = strrep(sprintf('%.4g', x), '-', '−');
end
