function problema_8_52()
  % Problema 8.52 (Alexander y Sadiku, 3.ª ed., sección 8.6): R y C a partir de la respuesta escalón.
  alfa = 300;  omega_d = 400;  L = 50e-3;
  omega0 = hypot(alfa, omega_d);
  C = 1 / (omega0^2 * L);
  R = 1 / (2 * alfa * C);
  imprimir({'ω0 [rad/s]', omega0; 'R [Ω]', R; 'C [µF]', C * 1e6});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end
