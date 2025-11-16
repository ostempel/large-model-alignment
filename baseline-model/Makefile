download-movie-dataset:
	mkdir -p datasets/movielens
	curl -L https://files.grouplens.org/datasets/movielens/ml-20m.zip -o datasets/movie-dataset.zip
	unzip -o datasets/movie-dataset.zip -d datasets/movielens/tmp
	mv datasets/movielens/tmp/ml-20m/*.csv datasets/movielens/
	rm -r datasets/movielens/tmp
	rm datasets/movie-dataset.zip