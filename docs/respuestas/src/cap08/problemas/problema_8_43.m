function problema_8_43()
  % Problema 8.43 (Alexander y Sadiku, 3.ª ed., sección 8.5): R y C a partir de α y ωd.
  alfa = 8;  omega_d = 30;  L = 0.5;
  R = 2 * L * alfa;
  C = 1 / (L * (omega_d^2 + alfa^2));
  imprimir({'R [Ω]', R; 'C [mF]', C * 1e3});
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
