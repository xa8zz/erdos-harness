#pragma once
#include <stdexcept>
#include <utility>
#include <vector>

template<class Key,class Value> class FlatMap {
    std::vector<Key> keys;
    std::vector<Value> values;
    std::size_t occupied=0;

    void insert_no_grow(Key key,Value value) {
        std::size_t i=key.hash()&(keys.size()-1);
        while (keys[i] && !(keys[i]==key)) i=(i+1)&(keys.size()-1);
        if (!keys[i]) {keys[i]=key;++occupied;}
        values[i]=value;
    }
    void grow() {
        auto old_keys=std::move(keys);
        auto old_values=std::move(values);
        auto capacity=old_keys.empty() ? 1024 : old_keys.size()*2;
        keys.resize(capacity);
        values.resize(capacity);
        occupied=0;
        for (std::size_t i=0;i<old_keys.size();++i) if (old_keys[i])
            insert_no_grow(old_keys[i],old_values[i]);
    }
public:
    std::size_t size() const {return occupied;}
    const Value* find(Key key) const {
        if (keys.empty()) return nullptr;
        std::size_t i=key.hash()&(keys.size()-1);
        while (keys[i]) {
            if (keys[i]==key) return &values[i];
            i=(i+1)&(keys.size()-1);
        }
        return nullptr;
    }
    void insert(Key key,Value value) {
        if (!key) throw std::logic_error("empty flat-map key");
        if (keys.empty() || (occupied+1)*5>4*keys.size()) grow();
        insert_no_grow(key,value);
    }
};
