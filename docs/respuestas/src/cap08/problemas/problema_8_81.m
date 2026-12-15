function problema_8_81()
  % Problema 8.81 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): C y L de un RLC paralelo subamortiguado.
  R = 200;
  alfa = 1 / 0.25;  omega_d = 2 * pi * 4e3;
  C = 1 / (2 * R * alfa);
  L = 1 / ((omega_d^2 + alfa^2) * C);
  imprimir({'C [µF]', C * 1e6; 'L [µH]', L * 1e6});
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
